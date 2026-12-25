// #region solutie
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int fd[2], st;
    if (pipe(fd) == -1) { perror("pipe"); return 1; }

    pid_t lent = fork();
    if (lent == -1) { perror("fork"); return 1; }
    if (lent == 0) {                                   // stă până când părintele închide pipe-ul
        char c;
        close(fd[1]);
        _exit(read(fd[0], &c, 1) == 0 ? 2 : 9);
    }
    close(fd[0]);
    pid_t rapid = fork();
    if (rapid == -1) { perror("fork"); close(fd[1]); wait(NULL); return 1; }
    if (rapid == 0) _exit(1);

    pid_t r = waitpid(lent, &st, WNOHANG);             // nu blochează
    if (r == -1) { perror("waitpid"); return 1; }
    printf("waitpid(lent, WNOHANG) = %d: copilul inca ruleaza\n", (int)r);

    r = wait(&st);                                     // orice copil; se termină întâi cel rapid
    if (r == -1) { perror("wait"); return 1; }
    printf("wait: copilul %s, cod %d\n", r == rapid ? "rapid" : "lent", WEXITSTATUS(st));

    close(fd[1]);                                      // copilul lent se poate termina
    r = waitpid(lent, &st, 0);                         // exact acest copil, cu blocare
    if (r == -1) { perror("waitpid"); return 1; }
    printf("waitpid(lent, 0): copilul %s, cod %d\n", r == lent ? "lent" : "rapid", WEXITSTATUS(st));

    if (waitpid(-1, &st, WNOHANG) == -1) printf("nu mai sunt copii\n");
    return 0;
}
// #endregion
