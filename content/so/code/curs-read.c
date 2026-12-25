// #region solutie
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char *argv[])
{
    long cap;
    ssize_t r;
    int fd;
    if (argc != 3 || (cap = atol(argv[2])) <= 0) { fprintf(stderr, "utilizare: %s <fisier> <marime buffer>\n", argv[0]); return 1; }
    char *buf = malloc(cap);
    if (buf == NULL) { perror("malloc"); return 1; }
    if ((fd = open(argv[1], O_RDONLY)) < 0) { perror(argv[1]); free(buf); return 1; }
    do {
        r = read(fd, buf, cap);
        printf("read a intors %zd\n", r);
    } while (r > 0);
    if (r < 0) perror("read");
    free(buf);
    close(fd);
    return r < 0;
}
// #endregion
