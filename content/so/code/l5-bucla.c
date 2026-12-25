// #region solutie
#include <stdio.h>
#include <unistd.h>

int main(void) {
    printf("pid: %d\n", getpid());
    fflush(stdout);          // altfel textul poate rămâne în buffer când ieșirea nu e terminalul
    while (1)
        pause();             // doarme până vine un semnal, deci nu ocupă procesorul
}
// #endregion
