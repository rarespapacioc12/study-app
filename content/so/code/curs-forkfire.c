// #region solutie
#include <fcntl.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

#define MAX 50
static atomic_int gata = 0;

static void *asteapta(void *arg) {
    (void)arg;
    while (!gata) usleep(1000);
    return NULL;
}

static int numar_fire(void) {               // linia „Threads:” din /proc/self/status
    char buf[4096];
    int fd = open("/proc/self/status", O_RDONLY);
    if (fd == -1) return -1;
    ssize_t n = read(fd, buf, sizeof buf - 1);
    close(fd);
    if (n <= 0) return -1;
    buf[n] = '\0';
    char *p = strstr(buf, "Threads:");
    if (p == NULL) return -1;
    int k = 0;
    for (p += 8; *p == ' ' || *p == '\t'; p++) ;
    for (; *p >= '0' && *p <= '9'; p++) k = 10 * k + *p - '0';
    return k;
}

int main(int argc, char *argv[]) {
    int k = argc == 2 ? atoi(argv[1]) : -1, st;
    if (k < 0 || k > MAX) { fprintf(stderr, "utilizare: %s <0..%d>\n", argv[0], MAX); return 1; }
    pthread_t t[MAX];
    for (int i = 0; i < k; i++) {
        int e = pthread_create(&t[i], NULL, asteapta, NULL);
        if (e) { fprintf(stderr, "pthread_create: %s\n", strerror(e)); return 1; }
    }
    int parinte = numar_fire();
    pid_t p = fork();
    if (p == -1) { perror("fork"); return 1; }
    if (p == 0) _exit(numar_fire());        // copilul: doar funcții async-signal-safe
    if (waitpid(p, &st, 0) == -1) { perror("waitpid"); return 1; }
    gata = 1;
    for (int i = 0; i < k; i++) {
        int e = pthread_join(t[i], NULL);
        if (e) { fprintf(stderr, "pthread_join: %s\n", strerror(e)); return 1; }
    }
    printf("fire in parinte: %d, fire in copil: %d\n", parinte, WEXITSTATUS(st));
    return 0;
}
// #endregion
