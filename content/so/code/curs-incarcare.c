// #region solutie
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>

// ./prog biblioteca functie x     (funcție de forma double f(double))
int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "utilizare: %s biblioteca functie x\n", argv[0]); return 1; }
    void *lib = dlopen(argv[1], RTLD_LAZY);                 // abia acum se încarcă biblioteca
    if (!lib) { fprintf(stderr, "dlopen: %s\n", dlerror()); return 1; }
    double (*f)(double) = (double (*)(double))dlsym(lib, argv[2]);   // adresa rutinei
    if (!f) { fprintf(stderr, "dlsym: %s\n", dlerror()); dlclose(lib); return 1; }
    printf("%s(%s) = %g\n", argv[2], argv[3], f(atof(argv[3])));
    if (dlclose(lib)) { fprintf(stderr, "dlclose: %s\n", dlerror()); return 1; }
    return 0;
}
// #endregion
