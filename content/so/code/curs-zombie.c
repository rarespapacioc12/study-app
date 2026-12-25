// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

// Litera de stare din /proc/<pid>/stat (Linux): R, S, Z...
char stare(pid_t pid) {
    char nume[64], c = '?';
    snprintf(nume, sizeof nume, "/proc/%d/stat", pid);
    FILE *f = fopen(nume, "r");
    if (f == NULL) return '-';                    // procesul nu mai există
    if (fscanf(f, "%*d (%*[^)]) %c", &c) != 1) c = '?';
    fclose(f);
    return c;
}

int zombie(void) {
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) _exit(7);
    siginfo_t info;                               // aflăm că s-a terminat, fără să îl „culegem”
    if (waitid(P_PID, pid, &info, WEXITED | WNOWAIT) < 0) { perror("waitid"); return 1; }
    printf("inainte de wait: %c\n", stare(pid));
    int status;
    if (waitpid(pid, &status, 0) < 0) { perror("waitpid"); return 1; }
    printf("dupa wait: %c, cod %d\n", stare(pid), WEXITSTATUS(status));
    return 0;
}

int orfan(void) {
    int p[2];
    if (pipe(p) < 0) { perror("pipe"); return 1; }
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {
        pid_t eu = getpid(), nepot = fork();
        if (nepot < 0) { perror("fork"); _exit(1); }
        if (nepot > 0) _exit(0);                  // se termină fără wait: nepotul rămâne orfan
        while (getppid() == eu) usleep(1000);     // până este adoptat
        printf("orfan: parintele era %d, acum este %d\n", eu, getppid());
        return 0;                                 // la ieșire se închide și p[1]
    }
    if (waitpid(pid, NULL, 0) < 0) { perror("waitpid"); return 1; }
    close(p[1]);
    char c;
    while (read(p[0], &c, 1) > 0) ;               // sfârșit de fișier când s-a terminat și nepotul
    return 0;
}

int main(int argc, char *argv[]) {
    if (argc == 2 && !strcmp(argv[1], "zombie")) return zombie();
    if (argc == 2 && !strcmp(argv[1], "orfan")) return orfan();
    fprintf(stderr, "utilizare: %s zombie|orfan\n", argv[0]);
    return 1;
}
// #endregion
