// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

int trimite(const char *msg) {
    int fd = open("myfifo", O_WRONLY);            // așteaptă până deschide cineva pentru citire
    if (fd < 0) { perror("open"); return 1; }
    int rau = write(fd, msg, strlen(msg)) < 0;
    if (rau) perror("write");
    close(fd);
    return rau;
}

int primeste(const char *cine) {
    char buf[100];
    size_t n = 0;
    ssize_t r;
    int fd = open("myfifo", O_RDONLY);            // așteaptă până deschide cineva pentru scriere
    if (fd < 0) { perror("open"); return 1; }
    while ((r = read(fd, buf + n, sizeof buf - 1 - n)) > 0) n += r;
    close(fd);
    if (r < 0) { perror("read"); return 1; }
    buf[n] = '\0';
    printf("%s received: %s\n", cine, buf);
    return 0;
}

int main(int argc, char *argv[]) {
    if (argc != 2 || (strcmp(argv[1], "ping") && strcmp(argv[1], "pong"))) {
        fprintf(stderr, "utilizare: %s ping|pong\n", argv[0]);
        return 1;
    }
    if (mkfifo("myfifo", 0600) < 0 && errno != EEXIST) { perror("mkfifo"); return 1; }
    if (!strcmp(argv[1], "ping"))                 // pe rând: întâi trimite, apoi primește
        return trimite("Ping from process 1") || primeste("Process1");
    return primeste("Process2") || trimite("Pong from process 2");
}
// #endregion
