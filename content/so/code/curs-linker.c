// #region solutie
#include <dlfcn.h>
#include <stdio.h>

// Încarcă o bibliotecă în timpul execuției și apelează din ea o funcție double -> double.
int main(int argc, char *argv[])
{
    const char *lib = argc > 1 ? argv[1] : "libm.so.6";
    const char *nume = argc > 2 ? argv[2] : "cos";
    double (*f)(double);

    void *h = dlopen(lib, RTLD_NOW);              // caută, încarcă și leagă biblioteca
    if (h == NULL) { fprintf(stderr, "%s\n", dlerror()); return 1; }
    *(void **)&f = dlsym(h, nume);                // adresa se află abia acum
    if (f == NULL) { fprintf(stderr, "%s\n", dlerror()); dlclose(h); return 1; }
    printf("%s(0) = %.1f\n", nume, f(0.0));
    dlclose(h);
    return 0;
}
// #endregion
