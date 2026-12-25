// #region solutie
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <sys/time.h>
#include <sys/wait.h>
#include <unistd.h>

// Afișează ce a scris comanda, citind obiectul prin mapare.
int afiseaza(int fd) {
    struct stat st;
    if (fstat(fd, &st) < 0) { perror("fstat"); return 1; }
    if (st.st_size == 0) return 0;                // mmap nu acceptă lungimea 0
    char *p = mmap(NULL, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    if (p == MAP_FAILED) { perror("mmap"); return 1; }
    fwrite(p, 1, st.st_size, stdout);
    munmap(p, st.st_size);
    return 0;
}

int main(int argc, char *argv[]) {
    if (argc != 2) { fprintf(stderr, "utilizare: %s fisier\n", argv[0]); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (f == NULL) { perror(argv[1]); return 1; }
    struct timeval *start = mmap(NULL, sizeof *start, PROT_READ | PROT_WRITE, MAP_SHARED | MAP_ANONYMOUS, -1, 0);
    if (start == MAP_FAILED) { perror("mmap"); return 1; }
    char nume[64], linie[1024];
    snprintf(nume, sizeof nume, "/time_%d", getpid());

    int rau = 0;
    while (!rau && fgets(linie, sizeof linie, f)) {
        char *args[128];
        int n = 0;
        for (char *c = strtok(linie, " \t\n"); c && n < 127; c = strtok(NULL, " \t\n")) args[n++] = c;
        args[n] = NULL;
        if (n == 0) continue;                     // linie goală

        int fd = shm_open(nume, O_CREAT | O_EXCL | O_RDWR, S_IRUSR | S_IWUSR);   // „fișierul” pentru ieșire
        if (fd < 0) { perror("shm_open"); return 1; }
        shm_unlink(nume);                         // dispare singur când se închide descriptorul

        fflush(stdout);
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); return 1; }
        if (pid == 0) {
            if (dup2(fd, STDOUT_FILENO) < 0) { perror("dup2"); _exit(126); }
            gettimeofday(start, NULL);            // în memoria partajată, ca să îl vadă părintele
            execvp(args[0], args);
            perror(args[0]);
            _exit(127);
        }
        int status;
        struct timeval stop;
        if (waitpid(pid, &status, 0) < 0) { perror("waitpid"); return 1; }
        gettimeofday(&stop, NULL);

        rau = afiseaza(fd);
        close(fd);
        printf("Timp de executie: %.6f s\n", (stop.tv_sec - start->tv_sec) + (stop.tv_usec - start->tv_usec) / 1e6);
        if (WIFEXITED(status)) printf("Cod de iesire: %d\n\n", WEXITSTATUS(status));
        else printf("Semnal de terminare: %d\n\n", WTERMSIG(status));
    }
    munmap(start, sizeof *start);
    fclose(f);
    return rau;
}
// #endregion
