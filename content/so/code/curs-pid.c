// #region solutie
#include <stdio.h>

// Fiecare proces face doi pași: load (citește next_available_pid) și store (scrie valoarea + 1).
// Încearcă toate cele 6 ordini posibile ale celor 4 pași.
int main(void) {
    int gresite = 0, ordini = 0;
    for (int ales = 0; ales < 16; ales++) {             // bitul k = 1: pasul k îl face P1
        if (__builtin_popcount(ales) != 2) continue;
        int next_available_pid = 2615, citit[2], pasi[2] = { 0, 0 };
        for (int k = 0; k < 4; k++) {
            int p = ales >> k & 1;
            if (pasi[p]++ == 0) { citit[p] = next_available_pid; printf("P%d:load ", p); }
            else { next_available_pid = citit[p] + 1; printf("P%d:store ", p); }
        }
        ordini++;
        gresite += citit[0] == citit[1];
        printf("-> %d %d%s\n", citit[0], citit[1], citit[0] == citit[1] ? " ACELASI PID" : "");
    }
    printf("%d din %d ordini sunt gresite\n", gresite, ordini);
    return 0;
}
// #endregion
