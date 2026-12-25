// #region solutie
#include <stdio.h>
#include <string.h>

struct { const char *din, *eveniment, *in; } arce[] = {
    {"new", "admitted", "ready"},          {"ready", "dispatch", "running"},
    {"running", "interrupt", "ready"},     {"running", "wait", "waiting"},
    {"waiting", "completion", "ready"},    {"running", "exit", "terminated"},
};

int main(int argc, char *argv[]) {
    const char *stare = "new";
    printf("%s\n", stare);
    for (int i = 1; i < argc; i++) {
        size_t k = 0, m = sizeof arce / sizeof arce[0];
        while (k < m && (strcmp(arce[k].din, stare) || strcmp(arce[k].eveniment, argv[i]))) k++;
        if (k == m) { printf("%s: imposibil din %s\n", argv[i], stare); return 1; }
        stare = arce[k].in;
        printf("%s -> %s\n", argv[i], stare);
    }
    return 0;
}
// #endregion
