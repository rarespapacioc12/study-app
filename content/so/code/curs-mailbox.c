// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    int n = argc == 2 ? atoi(argv[1]) : 1;        // câte mesaje trimite P1
    int a[2];                                     // „căsuța poștală” A
    if (pipe(a) < 0) { perror("pipe"); return 1; }
    for (int p = 2; p <= 3; p++) {
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); break; }
        if (pid == 0) {                           // P2 și P3 fac receive(A, mesaj)
            int mesaj, cate = 0;
            close(a[1]);
            while (read(a[0], &mesaj, sizeof mesaj) == (ssize_t)sizeof mesaj) cate++;
            printf("P%d a primit %d\n", p, cate);
            return 0;
        }
    }
    close(a[0]);
    for (int i = 0; i < n; i++)
        if (write(a[1], &i, sizeof i) != (ssize_t)sizeof i) { perror("write"); break; }
    close(a[1]);
    while (wait(NULL) > 0) ;
    return 0;
}
// #endregion
