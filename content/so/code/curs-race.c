// #region solutie
#include <stdio.h>

int main(void) {
    int cate[7] = {0};
    for (int m = 0; m < 64; m++) {                // bitul k = 1: la pasul k execută producătorul
        if (__builtin_popcount(m) != 3) continue; // fiecare are exact 3 instrucțiuni
        int counter = 5, r1 = 0, r2 = 0, p = 0, c = 0;
        for (int k = 0; k < 6; k++)
            if (m >> k & 1) switch (p++) {        // counter++
                case 0: r1 = counter; break;
                case 1: r1 = r1 + 1; break;
                case 2: counter = r1; break;
            } else switch (c++) {                 // counter--
                case 0: r2 = counter; break;
                case 1: r2 = r2 - 1; break;
                case 2: counter = r2; break;
            }
        cate[counter]++;
    }
    for (int v = 0; v < 7; v++)
        if (cate[v]) printf("counter = %d in %d ordini\n", v, cate[v]);
    return 0;
}
// #endregion
