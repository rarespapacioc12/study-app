// #region solutie
#include <stdio.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int fd[2];
    if (pipe(fd) < 0) { perror("pipe"); return 1; }
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {                               // copilul citește
        char buf[100];
        size_t n = 0;
        ssize_t r;
        close(fd[1]);                             // altfel read nu ar întoarce niciodată 0
        while ((r = read(fd[0], buf + n, sizeof buf - 1 - n)) > 0) n += r;
        if (r < 0) { perror("read"); return 1; }
        buf[n] = '\0';
        printf("Child received: %s\n", buf);
        close(fd[0]);
        return 0;
    }
    close(fd[0]);                                 // părintele scrie
    const char *msg = "Hello from parent";
    int rau = 0;
    if (write(fd[1], msg, strlen(msg)) < 0) { perror("write"); rau = 1; }
    close(fd[1]);                                 // copilul primește sfârșitul de fișier
    int status;
    if (wait(&status) < 0) { perror("wait"); return 1; }
    return rau || status != 0;
}
// #endregion
