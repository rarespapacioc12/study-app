// #region solutie
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

const int SIZE = 4096;
const char *name = "/OS";

int producator(void) {
    int fd = shm_open(name, O_CREAT | O_RDWR, 0666);
    if (fd < 0) { perror("shm_open"); return 1; }
    if (ftruncate(fd, SIZE) < 0) { perror("ftruncate"); shm_unlink(name); return 1; }
    char *ptr = mmap(NULL, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (ptr == MAP_FAILED) { perror("mmap"); shm_unlink(name); return 1; }
    char *p = ptr;
    p += sprintf(p, "%s", "Hello");               // sprintf întoarce câte caractere a scris
    p += sprintf(p, "%s", "World!");
    munmap(ptr, SIZE);
    close(fd);
    return 0;                                     // obiectul rămâne în sistem
}

int consumator(void) {
    int fd = shm_open(name, O_RDONLY, 0666);
    if (fd < 0) { perror("shm_open"); return 1; }
    char *ptr = mmap(NULL, SIZE, PROT_READ, MAP_SHARED, fd, 0);
    if (ptr == MAP_FAILED) { perror("mmap"); return 1; }
    printf("%s\n", ptr);
    munmap(ptr, SIZE);
    close(fd);
    if (shm_unlink(name) < 0) { perror("shm_unlink"); return 1; }
    return 0;
}

int main(int argc, char *argv[]) {
    if (argc == 2 && !strcmp(argv[1], "producator")) return producator();
    if (argc == 2 && !strcmp(argv[1], "consumator")) return consumator();
    fprintf(stderr, "utilizare: %s producator|consumator\n", argv[0]);
    return 1;
}
// #endregion
