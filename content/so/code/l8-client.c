// #region solutie
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    const char *ip = argc > 1 ? argv[1] : "127.0.0.1";
    int port = argc > 2 ? atoi(argv[2]) : 5000;   // portul din server.c

    struct sockaddr_in addr;
    memset(&addr, 0, sizeof addr);
    addr.sin_family = AF_INET;
    addr.sin_port = htons(port);                  // ordinea octeților din rețea
    if (inet_pton(AF_INET, ip, &addr.sin_addr) != 1) { fprintf(stderr, "adresa gresita: %s\n", ip); return 1; }

    int fd = socket(AF_INET, SOCK_STREAM, 0);
    if (fd < 0) { perror("socket"); return 1; }
    if (connect(fd, (struct sockaddr *)&addr, sizeof addr) < 0) { perror("connect"); close(fd); return 1; }

    char buf[4096];
    while (fgets(buf, sizeof buf, stdin)) {
        size_t n = strlen(buf), trimis = 0, primit = 0;
        while (trimis < n) {
            ssize_t k = send(fd, buf + trimis, n - trimis, MSG_NOSIGNAL);
            if (k < 0) { perror("send"); close(fd); return 1; }
            trimis += k;
        }
        while (primit < n) {                      // ecoul poate veni în mai multe bucăți
            ssize_t k = recv(fd, buf, n - primit, 0);
            if (k < 0) { perror("recv"); close(fd); return 1; }
            if (k == 0) { fprintf(stderr, "serverul a inchis conexiunea\n"); close(fd); return 1; }
            fwrite(buf, 1, k, stdout);
            primit += k;
        }
        fflush(stdout);
    }
    close(fd);
    return 0;
}
// #endregion
