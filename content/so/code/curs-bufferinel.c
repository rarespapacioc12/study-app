// #region solutie
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    int size = argc == 3 ? atoi(argv[1]) : 0, in = 0, out = 0;
    if (size < 2) { fprintf(stderr, "utilizare: %s dimensiune operatii, de ex. 4 PPPPCP\n", argv[0]); return 1; }
    for (char *op = argv[2]; *op; op++) {
        if (*op == 'P') {
            if ((in + 1) % size == out) { printf("P asteapta: plin\n"); continue; }
            in = (in + 1) % size;                 // buffer[in] = element; in = (in + 1) % size
        } else {
            if (in == out) { printf("C asteapta: gol\n"); continue; }
            out = (out + 1) % size;
        }
        printf("%c in=%d out=%d ocupate=%d\n", *op, in, out, (in - out + size) % size);
    }
    return 0;
}
// #endregion
