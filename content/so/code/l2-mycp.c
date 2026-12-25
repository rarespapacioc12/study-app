// #region solutie
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <sys/stat.h>
#include <unistd.h>

int main(int argc, char *argv[])
{
    char buf[8192];
    struct stat ss, sd;
    ssize_t r;
    int src, dst;

    if (argc != 3) {
        fprintf(stderr, "utilizare: %s <sursa> <destinatie>\n", argv[0]);
        return 1;
    }

    // 1. sursa: o deschidem întâi, ca să nu creăm destinația degeaba
    if ((src = open(argv[1], O_RDONLY)) < 0) { perror(argv[1]); return 1; }
    if (fstat(src, &ss) < 0) { perror("fstat"); return 1; }
    if (S_ISDIR(ss.st_mode)) { errno = EISDIR; perror(argv[1]); return 1; }

    // 2. destinația: creată cu drepturile sursei; fără O_TRUNC, până știm că nu e chiar sursa
    dst = open(argv[2], O_WRONLY | O_CREAT, ss.st_mode & 0777);
    if (dst < 0) { perror(argv[2]); return 1; }
    if (fstat(dst, &sd) < 0) { perror("fstat"); return 1; }
    if (ss.st_dev == sd.st_dev && ss.st_ino == sd.st_ino) {
        fprintf(stderr, "sursa si destinatia sunt acelasi fisier\n");
        return 1;
    }
    if (S_ISREG(sd.st_mode) && ftruncate(dst, 0) < 0) { perror("ftruncate"); return 1; }

    // 3. copierea: read întoarce 0 la sfârșitul fișierului
    while ((r = read(src, buf, sizeof buf)) > 0) {
        ssize_t scris = 0;
        while (scris < r) {               // scrieri parțiale
            ssize_t w = write(dst, buf + scris, r - scris);
            if (w < 0) { perror("write"); return 1; }
            scris += w;
        }
    }
    if (r < 0) { perror("read"); return 1; }

    // 4. close poate raporta o eroare de scriere întârziată
    if (close(src) < 0 || close(dst) < 0) { perror("close"); return 1; }
    return 0;
}
// #endregion
