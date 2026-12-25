// #region solutie
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    int k = argc == 2 ? atoi(argv[1]) : 3;        // câte apeluri fork() unul după altul
    if (k < 0 || k > 10) { fprintf(stderr, "k intre 0 si 10\n"); return 1; }
    int p[2];
    if (pipe(p) < 0) { perror("pipe"); return 1; }
    pid_t radacina = getpid();

    for (int i = 0; i < k; i++)
        if (fork() < 0) { perror("fork"); _exit(1); }

    if (write(p[1], "x", 1) != 1) _exit(1);       // fiecare proces lasă un semn în pipe
    close(p[1]);
    if (getpid() != radacina) {
        while (wait(NULL) > 0) ;                  // își așteaptă copiii direcți
        _exit(0);
    }
    int total = 0;
    char c;
    while (read(p[0], &c, 1) > 0) total++;        // se oprește când toate procesele au închis p[1]
    while (wait(NULL) > 0) ;
    printf("%d procese\n", total);
    return 0;
}
// #endregion
