// #region solutie
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

#define MAX 1000
static volatile sig_atomic_t eliberati, apeluri;

static void gresit(int semnal) {            // presupune un semnal pentru fiecare copil
    (void)semnal;
    int vechi = errno;
    apeluri++;
    if (waitpid(-1, NULL, WNOHANG) > 0) eliberati++;
    errno = vechi;
}

static void corect(int semnal) {
    (void)semnal;
    int vechi = errno;
    apeluri++;
    while (waitpid(-1, NULL, WNOHANG) > 0) eliberati++;
    errno = vechi;
}

static void incearca(const char *nume, void (*handler)(int), int n) {
    static pid_t copii[MAX];
    struct sigaction sa = { 0 };
    sigset_t blocat, vechi;
    eliberati = apeluri = 0;
    sa.sa_handler = handler;
    sigemptyset(&sa.sa_mask);
    if (sigaction(SIGCHLD, &sa, NULL) == -1) { perror("sigaction"); exit(1); }

    // cu SIGCHLD blocat, toți copiii se termină „simultan” din punctul de vedere al părintelui
    sigemptyset(&blocat);
    sigaddset(&blocat, SIGCHLD);
    if (sigprocmask(SIG_BLOCK, &blocat, &vechi) == -1) { perror("sigprocmask"); exit(1); }
    for (int i = 0; i < n; i++) {
        copii[i] = fork();
        if (copii[i] == -1) { perror("fork"); exit(1); }
        if (copii[i] == 0) _exit(0);
    }
    for (int i = 0; i < n; i++) {           // așteaptă terminarea, dar lasă copilul zombie (WNOWAIT)
        siginfo_t info;
        if (waitid(P_PID, copii[i], &info, WEXITED | WNOWAIT) == -1) { perror("waitid"); exit(1); }
    }
    if (sigprocmask(SIG_SETMASK, &vechi, NULL) == -1) { perror("sigprocmask"); exit(1); }   // aici rulează handler-ul

    int zombie = 0;
    while (wait(NULL) > 0) zombie++;        // curățăm ce a rămas
    printf("%s: %d copii, handler rulat de %d ori, eliberati %d, ramasi zombie %d\n",
           nume, n, (int)apeluri, (int)eliberati, zombie);
}

int main(int argc, char *argv[]) {
    int n = argc > 1 ? atoi(argv[1]) : 30;
    if (n < 1 || n > MAX) { fprintf(stderr, "utilizare: %s [1..%d]\n", argv[0], MAX); return 1; }
    incearca("un waitpid", gresit, n);
    incearca("bucla WNOHANG", corect, n);
    return 0;
}
// #endregion
