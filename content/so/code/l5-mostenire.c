// #region solutie
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

static void handler(int semnal) { (void)semnal; }

static const char *actiune(int semnal) {
    struct sigaction sa;
    if (sigaction(semnal, NULL, &sa) == -1) return "eroare";       // doar citește acțiunea curentă
    return sa.sa_handler == SIG_DFL ? "implicita" : sa.sa_handler == SIG_IGN ? "ignorat" : "handler";
}

static void raport(const char *unde) {
    printf("%s: SIGUSR1 %s, SIGUSR2 %s\n", unde, actiune(SIGUSR1), actiune(SIGUSR2));
    fflush(stdout);
}

int main(int argc, char *argv[]) {
    if (argc > 1 && strcmp(argv[1], "dupa-exec") == 0) { raport("dupa exec"); return 0; }

    struct sigaction sa = { 0 };
    sigemptyset(&sa.sa_mask);
    sa.sa_handler = SIG_IGN;
    if (sigaction(SIGUSR1, &sa, NULL) == -1) { perror("sigaction"); return 1; }
    sa.sa_handler = handler;
    if (sigaction(SIGUSR2, &sa, NULL) == -1) { perror("sigaction"); return 1; }
    raport("parinte");

    pid_t p = fork();
    if (p == -1) { perror("fork"); return 1; }
    if (p == 0) {
        raport("dupa fork");
        execl("/proc/self/exe", argv[0], "dupa-exec", (char *)NULL);
        perror("execl");
        _exit(1);
    }
    int st;
    if (waitpid(p, &st, 0) == -1) { perror("waitpid"); return 1; }
    return WIFEXITED(st) ? WEXITSTATUS(st) : 1;
}
// #endregion
