// #region solutie
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

typedef long register_t;

// Fiecare argument ocupă un loc cât un registru; valoarea stă la început (little-endian) sau la sfârșit (big-endian).
#define syscallarg(x) union {                                                        \
    register_t pad;                                                                  \
    struct { x datum; } le;                                                          \
    struct { int8_t pad[sizeof(register_t) - sizeof(x)]; x datum; } be;              \
}
#define SCARG_LE(p, k) ((p)->k.le.datum)
#define SCARG_BE(p, k) ((p)->k.be.datum)

struct sys_exemplu_args {
    syscallarg(int) fd;
    syscallarg(const char *) buf;
};

int main(void)
{
    const char *sir = "foo";
    register_t arg[2] = { 5, (register_t)sir };   // ce a pus kernelul, din registre
    struct sys_exemplu_args uap;
    memcpy(&uap, arg, sizeof uap);

    printf("structura are %zu octeti, buf incepe la %zu\n", sizeof uap, offsetof(struct sys_exemplu_args, buf));
    printf("le: fd = %d, buf = %s\n", SCARG_LE(&uap, fd), SCARG_LE(&uap, buf));
    printf("be: fd = %d (gresit pe o masina little-endian)\n", SCARG_BE(&uap, fd));
    return 0;
}
// #endregion
