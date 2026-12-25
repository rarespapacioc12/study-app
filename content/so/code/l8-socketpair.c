// #region solutie
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/wait.h>
#include <unistd.h>

int trimite(int fd, const char *s, size_t n) {    // send poate trimite doar o parte
    while (n > 0) {
        ssize_t k = send(fd, s, n, 0);
        if (k < 0) { perror("send"); return -1; }
        s += k; n -= k;
    }
    return 0;
}

// O linie de pe socket, octet cu octet: 1 = am primit, 0 = celălalt a terminat, -1 = eroare.
int primeste(int fd, char *s, size_t max) {
    size_t n = 0;
    while (n < max - 1) {
        ssize_t k = recv(fd, s + n, 1, 0);
        if (k < 0) { perror("recv"); return -1; }
        if (k == 0) break;
        if (s[n++] == '\n') break;
    }
    s[n] = '\0';
    return n > 0;
}

int dialog(int fd, const char *fisier, const char *eu, int incep) {
    FILE *f = fopen(fisier, "r");
    if (f == NULL) { perror(fisier); return 1; }
    char buf[1024];
    int am = 1, are = 1, rand = incep;            // am / are de trimis; al cui e rândul
    while (am || are) {
        if (rand && am) {
            if (fgets(buf, sizeof buf - 1, f)) {
                if (!strchr(buf, '\n')) strcat(buf, "\n");   // mesajul se termină mereu cu \n
                if (trimite(fd, buf, strlen(buf)) < 0) return 1;
            } else {
                am = 0;
                shutdown(fd, SHUT_WR);            // gata de trimis, dar încă primesc
            }
        } else if (!rand && are) {
            int r = primeste(fd, buf, sizeof buf);
            if (r < 0) return 1;
            if (r == 0) are = 0;
            else { printf("%s a primit: %s", eu, buf); fflush(stdout); }
        }
        rand = !rand;
    }
    fclose(f);
    return 0;
}

int main(void) {
    int s[2];
    if (socketpair(AF_UNIX, SOCK_STREAM, 0, s) < 0) { perror("socketpair"); return 1; }
    signal(SIGPIPE, SIG_IGN);                     // send întoarce EPIPE în loc să oprească procesul
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        close(s[0]);
        int r = dialog(s[1], "mesaj_copil.txt", "Copilul", 1);
        close(s[1]);
        return r;
    }
    close(s[1]);
    int r = dialog(s[0], "mesaj_parinte.txt", "Parintele", 0), status;
    close(s[0]);
    if (wait(&status) < 0) { perror("wait"); return 1; }
    return r || status != 0;
}
// #endregion
