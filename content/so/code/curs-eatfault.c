// #region solutie
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

static double real(const char *s, double max) {
    char *e;
    errno = 0;
    double v = strtod(s, &e);
    if (e == s || *e != 0 || errno != 0 || !(v >= 0 && v <= max)) {
        fprintf(stderr, "argument invalid: %s\n", s);
        exit(1);
    }
    return v;
}

int main(int argc, char **argv) {
    if (argc != 7) {
        fprintf(stderr, "utilizare: %s <memorie ns> <serviciu ns, victimă curată> <serviciu ns, victimă modificată> <fracția modificate> <p> <degradare %%>\n", argv[0]);
        return 1;
    }
    double mem = real(argv[1], 1e12), curat = real(argv[2], 1e15), murdar = real(argv[3], 1e15);
    double f = real(argv[4], 1), p = real(argv[5], 1), proc = real(argv[6], 1e9);
    double serviciu = (1 - f) * curat + f * murdar;         // media timpului de tratare
    double eat = (1 - p) * mem + p * serviciu;
    if (mem == 0 || serviciu <= mem) { fprintf(stderr, "timpul de tratare trebuie să fie mai mare decât accesul la memorie\n"); return 1; }
    double pmax = mem * proc / 100 / (serviciu - mem);      // din mem + p (serviciu - mem) < mem (1 + proc/100)
    printf("timp mediu de tratare: %.1f ns\n", serviciu);
    printf("EAT: %.1f ns, de %.2f ori mai lent\n", eat, eat / mem);
    if (pmax > 0) printf("degradare sub %g%%: p < %.4e, un page fault la peste %.0f accesuri\n", proc, pmax, 1 / pmax);
    return 0;
}
// #endregion
