// #region solutie
#include <unistd.h>

int main(void)
{
    const char msg[] = "Hello, World!\n";
    size_t n = sizeof msg - 1;            // fără '\0' de la final: 14 octeți
    size_t scris = 0;

    while (scris < n) {                   // write poate scrie mai puțin decât i-am cerut
        ssize_t w = write(STDOUT_FILENO, msg + scris, n - scris);
        if (w < 0) {
            // perror este din bibliotecă, deci scriem mesajul tot cu write
            (void)!write(STDERR_FILENO, "eroare la write\n", 16);
            _exit(1);
        }
        scris += w;
    }
    _exit(0);                             // apelul de sistem, nu exit(3) din libc
}
// #endregion
