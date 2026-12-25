// #region solutie
#include <signal.h>
#include <stdio.h>
#include <unistd.h>

static volatile sig_atomic_t primite = 0;

static void handler(int semnal) {
    (void)semnal;
    primite++;
}

int main(void) {
    struct sigaction sa = { 0 };
    sa.sa_handler = handler;
    sigemptyset(&sa.sa_mask);
    if (sigaction(SIGUSR1, &sa, NULL) == -1) { perror("sigaction"); return 1; }

    if (raise(SIGUSR1) != 0) { perror("raise"); return 1; }
    printf("dupa raise: %d\n", (int)primite);

    if (kill(getpid(), SIGUSR1) == -1) { perror("kill"); return 1; }   // același efect
    printf("dupa kill(getpid(), ...): %d\n", (int)primite);
    return 0;
}
// #endregion
