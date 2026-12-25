// #region solutie
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

// Scrie întrebarea, apoi citește un nume (o linie). Întoarce 0 la succes.
static int cere(const char *intrebare, char *nume, size_t max)
{
    size_t n = 0;
    char c;
    ssize_t r;
    if (write(STDOUT_FILENO, intrebare, strlen(intrebare)) < 0) { perror("write"); return -1; }
    while ((r = read(STDIN_FILENO, &c, 1)) == 1 && c != '\n') {
        if (n + 1 == max) { fprintf(stderr, "nume prea lung\n"); return -1; }
        nume[n++] = c;
    }
    if (r < 0) { perror("read"); return -1; }
    nume[n] = '\0';
    return 0;
}

int main(void)
{
    char sursa[PATH_MAX], dest[PATH_MAX], buf[4096];
    const char gata[] = "copiere terminata\n";
    ssize_t r;
    int s, d;

    if (cere("fisier sursa: ", sursa, sizeof sursa) < 0) return 1;
    if (cere("fisier destinatie: ", dest, sizeof dest) < 0) return 1;

    if ((s = open(sursa, O_RDONLY)) < 0) { perror(sursa); return 1; }          // nu există: abandon
    d = open(dest, O_WRONLY | O_CREAT | O_EXCL, 0644);                         // există deja: abandon
    if (d < 0) { perror(dest); return 1; }

    while ((r = read(s, buf, sizeof buf)) > 0)
        for (ssize_t scris = 0, w; scris < r; scris += w)
            if ((w = write(d, buf + scris, r - scris)) < 0) { perror("write"); return 1; }
    if (r < 0) { perror("read"); return 1; }

    if (close(s) < 0 || close(d) < 0) { perror("close"); return 1; }
    if (write(STDOUT_FILENO, gata, sizeof gata - 1) < 0) { perror("write"); return 1; }
    return 0;
}
// #endregion
