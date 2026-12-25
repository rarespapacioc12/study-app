// #region solutie
#include <fcntl.h>
#include <semaphore.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

// Funcțiile sem_* întorc -1 și setează errno.
#define VERIF_SEM(apel) do { if ((apel) == -1) { perror(#apel); exit(EXIT_FAILURE); } } while (0)

int main(int argc, char **argv)
{
    int procese = argc > 1 ? atoi(argv[1]) : 4, repetari = argc > 2 ? atoi(argv[2]) : 100;
    if (procese < 1 || procese > 50 || repetari < 1) {
        fprintf(stderr, "utilizare: %s [procese] [repetări]\n", argv[0]);
        return EXIT_FAILURE;
    }
    char nume[64];
    snprintf(nume, sizeof nume, "/so_sem_%d", (int)getpid());
    sem_t *sem = sem_open(nume, O_CREAT | O_EXCL, 0600, 1);
    if (sem == SEM_FAILED) {
        perror("sem_open");
        return EXIT_FAILURE;
    }
    int fd = open("contor.bin", O_RDWR | O_CREAT | O_TRUNC, 0600), zero = 0;
    if (fd == -1 || pwrite(fd, &zero, sizeof zero, 0) != sizeof zero) {
        perror("contor.bin");
        sem_unlink(nume);
        return EXIT_FAILURE;
    }
    fflush(stdout);
    int pornite = 0, esec = 0;
    for (; pornite < procese; pornite++) {
        pid_t pid = fork();
        if (pid == -1) {
            perror("fork");
            esec = 1;
            break;
        }
        if (pid == 0) {
            sem_t *s = sem_open(nume, 0);          // îl găsește după nume, ca un proces oarecare
            if (s == SEM_FAILED) {
                perror("sem_open");
                _exit(EXIT_FAILURE);
            }
            for (int i = 0; i < repetari; i++) {
                int x;
                VERIF_SEM(sem_wait(s));            // citire, adunare, scriere: secțiune critică
                if (pread(fd, &x, sizeof x, 0) != sizeof x || (x++, pwrite(fd, &x, sizeof x, 0) != sizeof x)) {
                    perror("contor.bin");
                    VERIF_SEM(sem_post(s));
                    _exit(EXIT_FAILURE);
                }
                VERIF_SEM(sem_post(s));
            }
            VERIF_SEM(sem_close(s));
            _exit(0);
        }
    }
    for (int i = 0; i < pornite; i++) {
        int st;
        if (wait(&st) == -1 || !WIFEXITED(st) || WEXITSTATUS(st))
            esec = 1;
    }
    int x = -1;
    if (pread(fd, &x, sizeof x, 0) != sizeof x)
        esec = 1;
    printf("contor = %d\n", x);
    close(fd);
    VERIF_SEM(sem_close(sem));
    VERIF_SEM(sem_unlink(nume));                   // altfel numele rămâne în sistem după terminare
    return esec ? EXIT_FAILURE : 0;
}
// #endregion
