// #region solutie
#include <arpa/inet.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void octeti(const char *ce, uint32_t x) {
    unsigned char b[4];
    memcpy(b, &x, 4);                             // exact cum stau în memorie
    printf("%s: %02x %02x %02x %02x\n", ce, b[0], b[1], b[2], b[3]);
}

int main(int argc, char *argv[]) {
    uint32_t x = argc == 2 ? strtoul(argv[1], NULL, 10) : 1000;
    uint32_t retea = htonl(x);                    // împachetare: ordinea din rețea, big-endian
    octeti("in memorie", x);
    octeti("in mesaj", retea);
    printf("citit fara conversie: %u\n", retea);
    printf("citit cu ntohl: %u\n", ntohl(retea));
    return 0;
}
// #endregion
