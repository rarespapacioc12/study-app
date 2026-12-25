// #region solutie
#include <errno.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/stat.h>

int main(int argc, char *argv[])
{
    struct stat sb;
    if (argc != 2) { fprintf(stderr, "utilizare: %s <fisier>\n", argv[0]); return 1; }
    if (stat(argv[1], &sb) < 0) {
        int e = errno;                    // salvat: apelurile următoare îl pot schimba
        perror(argv[1]);
        return e;
    }
    printf("dimensiune: %jd octeti\n", (intmax_t)sb.st_size);
    printf("pe disc: %jd octeti\n", (intmax_t)sb.st_blocks * 512);
    printf("drepturi: %03o\n", (unsigned)(sb.st_mode & 0777));
    return 0;
}
// #endregion
