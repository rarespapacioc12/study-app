// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    if (argc != 2 || (strcmp(argv[1], "A") && strcmp(argv[1], "B"))) {
        fprintf(stderr, "utilizare: %s A|B\n", argv[0]);
        return 1;
    }
    int a = argv[1][0] == 'A';
    const char *scriu = a ? "fifo1" : "fifo2", *citesc = a ? "fifo2" : "fifo1";
    if ((mkfifo("fifo1", 0600) < 0 && errno != EEXIST) || (mkfifo("fifo2", 0600) < 0 && errno != EEXIST)) {
        perror("mkfifo");
        return 1;
    }
    signal(SIGPIPE, SIG_IGN);                     // dacă celălalt a plecat, write întoarce EPIPE

    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    char buf[1024];
    if (pid == 0) {                               // copilul: FIFO -> ecran
        int fd = open(citesc, O_RDONLY);
        if (fd < 0) { perror(citesc); return 1; }
        FILE *f = fdopen(fd, "r");
        if (f == NULL) { perror("fdopen"); return 1; }
        while (fgets(buf, sizeof buf, f)) {
            printf("%s: %s", a ? "B" : "A", buf);
            fflush(stdout);
        }
        printf("%s a iesit\n", a ? "B" : "A");
        fclose(f);
        return 0;
    }
    int fd = open(scriu, O_WRONLY);               // părintele: tastatură -> FIFO
    if (fd < 0) { perror(scriu); kill(pid, SIGTERM); wait(NULL); return 1; }
    while (fgets(buf, sizeof buf, stdin))
        if (write(fd, buf, strlen(buf)) < 0) { perror("write"); break; }
    close(fd);                                    // Ctrl-D: celălalt vede sfârșitul
    if (wait(NULL) < 0) { perror("wait"); return 1; }   // mai primim până iese și el
    return 0;
}
// #endregion
