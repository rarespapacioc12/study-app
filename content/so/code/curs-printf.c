// #region solutie
#include <stdio.h>
#include <unistd.h>

int main(void)
{
    int n = printf("A");                  // rămâne în bufferul bibliotecii
    if (write(STDOUT_FILENO, "B", 1) < 0) { perror("write"); return 1; }   // ajunge direct la kernel
    int m = printf("C\n");
    fprintf(stderr, "printf a intors %d si %d\n", n, m);
    if (fflush(stdout) == EOF) { perror("fflush"); return 1; }
    return 0;
}
// #endregion
