// #region solutie
#include <stdio.h>
#include <stdlib.h>

int x;                                            // date neinițializate
int y = 15;                                       // date inițializate

int main(int argc, char *argv[]) {
    int *values;                                  // pointerul stă pe stivă
    int i;
    values = malloc(sizeof(int) * 5);             // cele 5 valori stau pe heap
    if (values == NULL) { perror("malloc"); return 1; }
    for (i = 0; i < 5; i++) values[i] = i;

    printf("text   main      %p\n", (void *)main);
    printf("data   y         %p\n", (void *)&y);
    printf("bss    x         %p\n", (void *)&x);
    printf("heap   values[0] %p\n", (void *)&values[0]);
    printf("stack  values    %p\n", (void *)&values);
    printf("args   argv[0]   %p\n", (void *)argv[0]);
    free(values);
    return argc == 1 ? 0 : 1;
}
// #endregion
