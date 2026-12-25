// #region solutie
#include <stdio.h>
#include <stdlib.h>

#define MAX 20

/* prog felie pasi factor... : model simplificat al CFS, cu sarcini mereu gata de rulare.
   vruntime creste cu felie * factor; factor 1 = prioritatea normala, mai mare = prioritate mai mica. */
int main(int argc, char *argv[])
{
    int n = argc - 3, felie, pasi, factor[MAX], vruntime[MAX] = {0}, real[MAX] = {0};
    if (n < 1 || n > MAX || (felie = atoi(argv[1])) <= 0 || (pasi = atoi(argv[2])) <= 0) {
        fprintf(stderr, "utilizare: %s felie pasi factor...\n", argv[0]);
        return 1;
    }
    for (int i = 0; i < n; i++)
        if ((factor[i] = atoi(argv[i + 3])) <= 0) {
            fprintf(stderr, "factor gresit: %s\n", argv[i + 3]);
            return 1;
        }
    printf("ordine:");
    for (int k = 0; k < pasi; k++) {
        int best = 0; /* cel mai mic vruntime; la egalitate, primul */
        for (int i = 1; i < n; i++)
            if (vruntime[i] < vruntime[best])
                best = i;
        vruntime[best] += felie * factor[best];
        real[best] += felie;
        printf(" T%d", best + 1);
    }
    printf("\n");
    for (int i = 0; i < n; i++)
        printf("T%d timp real %d vruntime %d\n", i + 1, real[i], vruntime[i]);
    return 0;
}
// #endregion
