// #region solutie
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <unistd.h>

static void handler(int semnal) {
    (void)semnal;
    int vechi = errno;                          // write poate schimba errno
    const char mesaj[] = "Am primit SIGINT, dar continui.\n";
    if (write(STDOUT_FILENO, mesaj, sizeof mesaj - 1) == -1) _exit(1);
    errno = vechi;
}

int main(void) {
    struct sigaction sa = { 0 };
    sa.sa_handler = handler;
    sigemptyset(&sa.sa_mask);
    if (sigaction(SIGINT, &sa, NULL) == -1) { perror("sigaction"); return 1; }

    printf("pid: %d\n", getpid());
    fflush(stdout);
    while (1)
        pause();             // după handler, pause se întoarce, iar bucla îl reia
}
// #endregion
