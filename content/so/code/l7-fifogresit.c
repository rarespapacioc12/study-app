// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    if (mkfifo("myfifo", 0600) < 0 && errno != EEXIST) { perror("mkfifo"); return 1; }
    int fd = open("myfifo", O_RDWR);              // ca în writer.c din laborator
    if (fd < 0) { perror("open"); return 1; }
    char msg[] = "Ping from process 1", buf[100];
    if (write(fd, msg, sizeof msg) < 0) { perror("write"); return 1; }
    if (read(fd, buf, sizeof buf) < 0) { perror("read"); return 1; }
    printf("Process1 received: %s\n", buf);       // propriul mesaj!
    close(fd);
    unlink("myfifo");
    return 0;
}
// #endregion
