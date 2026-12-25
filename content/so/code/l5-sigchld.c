// #region solutie
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

#define MAX 1000
static pid_t pid_terminat[MAX];
static int stare[MAX];
static volatile sig_atomic_t terminati = 0, apeluri = 0;

static void handler(int semnal) {
    (void)semnal;
    int vechi = errno, st;
    pid_t p;
    apeluri++;
    while ((p = waitpid(-1, &st, WNOHANG)) > 0) {   // eliberează TOȚI copiii terminați
        pid_terminat[terminati] = p;
        stare[terminati] = st;
        terminati++;
    }
    errno = vechi;
}

int main(int argc, char *argv[]) {
    int n = argc > 1 ? atoi(argv[1]) : 30, creati = 0;
    if (n < 1 || n > MAX) { fprintf(stderr, "utilizare: %s [1..%d]\n", argv[0], MAX); return 1; }

    struct sigaction sa = { 0 };
    sa.sa_handler = handler;
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = SA_RESTART;
    if (sigaction(SIGCHLD, &sa, NULL) == -1) { perror("sigaction"); return 1; }

    // SIGCHLD stă blocat; îl primim doar în sigsuspend, deci nu pierdem trezirea
    sigset_t blocat, vechi;
    sigemptyset(&blocat);
    sigaddset(&blocat, SIGCHLD);
    if (sigprocmask(SIG_BLOCK, &blocat, &vechi) == -1) { perror("sigprocmask"); return 1; }

    for (int i = 0; i < n; i++) {
        pid_t p = fork();
        if (p == -1) { perror("fork"); break; }
        if (p == 0) {
            sleep(1);                               // sarcina copilului
            _exit(i % 7);
        }
        creati++;
    }
    while (terminati < creati)
        sigsuspend(&vechi);                         // deblochează și așteaptă, atomic

    for (int i = 0; i < creati; i++)
        if (WIFEXITED(stare[i]))
            printf("copilul %d a iesit cu codul %d\n", pid_terminat[i], WEXITSTATUS(stare[i]));
    printf("eliberati: %d, handler rulat de %d ori\n", (int)terminati, (int)apeluri);
    if (waitpid(-1, NULL, WNOHANG) == -1 && errno == ECHILD) printf("niciun zombie\n");
    return creati == n ? 0 : 1;
}
// #endregion
