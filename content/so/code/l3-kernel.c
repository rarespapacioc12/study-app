// Codul de kernel din Lab 3 și din model, compilat cu o machetă a kernelului în spațiul utilizator.
// Macheta (tot ce este în afara regiunilor) imită copyin, copyout, copyinstr, malloc(9), free(9), printf(9).
#include <errno.h>
#include <limits.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>

struct proc { int pid; };
typedef long kreg_t;
#define register_t kreg_t
#define syscallarg(x) union {                                                                      \
    register_t pad;                                                                                \
    struct { x datum; } le;                                                                        \
    struct { int8_t pad[sizeof(register_t) < sizeof(x) ? 0 : sizeof(register_t) - sizeof(x)]; x datum; } be; \
}
#define SCARG(p, k) ((p)->k.le.datum)
struct sys_khello_args { syscallarg(const char *) msg; };
struct sys_kconcat_args { syscallarg(char *) s1; syscallarg(char *) s2; syscallarg(char *) dst; syscallarg(size_t) len; };
struct sys_kcp_args { syscallarg(const void *) src; syscallarg(void *) dst; syscallarg(size_t) len; };

#define USER (1 << 20)
static char *user;                        // „spațiul utilizator”; orice altă adresă este invalidă
static int blocuri;                       // blocuri de kernel nealiberate

static int valid(const void *a, size_t n)
{
    uintptr_t x = (uintptr_t)a, u = (uintptr_t)user;
    return x >= u && x < u + USER && n <= u + USER - x;
}
static int copyin(const void *u, void *k, size_t n)
{
    if (valid(k, 1)) abort();             // argumente inversate
    if (!valid(u, n)) return EFAULT;
    memcpy(k, u, n);
    return 0;
}
static int copyout(const void *k, void *u, size_t n)
{
    if (valid(k, 1)) abort();
    if (!valid(u, n)) return EFAULT;
    memcpy(u, k, n);
    return 0;
}
static int copyinstr(const void *u, void *k, size_t max, size_t *done)
{
    if (valid(k, 1)) abort();
    for (size_t i = 0; i < max; i++) {
        if (!valid((const char *)u + i, 1)) return EFAULT;
        if ((((char *)k)[i] = ((const char *)u)[i]) == '\0') { if (done != NULL) *done = i + 1; return 0; }
    }
    return ENAMETOOLONG;                  // fără '\0' în k
}
static void *kmalloc(size_t n)
{
    size_t *p = malloc(sizeof(size_t) + n);
    if (p == NULL || n == 0) abort();
    *p = n; blocuri++;
    return memset(p + 1, 0xAA, n);        // gunoi: ce nu a fost scris nu trebuie să ajungă la utilizator
}
static void kfree(void *a, size_t n)
{
    size_t *p = (size_t *)a - 1;
    if (*p != n) abort();                 // free(9) cere dimensiunea reală
    blocuri--;
    free(p);
}
#define M_TEMP 127
#define M_WAITOK 1
#define malloc(n, tip, mod) kmalloc(n)
#define free(a, tip, n) kfree(a, n)

// #region khello
/*
 * În /sys/kern/syscalls.master:
 *   331  STD  { int sys_khello(const char *msg); }
 * În /sys/kern/sys_generic.c (antetele necesare sunt deja incluse acolo):
 */
int
sys_khello(struct proc *p, void *v, register_t *retval)
{
    struct sys_khello_args /* {
        syscallarg(const char *) msg;
    } */ *uap = v;
    char kmsg[100];
    int error;

    /* mesajul este la o adresă din spațiul utilizator: îl aducem în kernel */
    error = copyinstr(SCARG(uap, msg), kmsg, sizeof(kmsg), NULL);
    if (error != 0)
        return error;                     /* EFAULT sau ENAMETOOLONG */

    printf("khello: %s\n", kmsg);         /* printf(9): consolă și jurnal */
    *retval = 0;                          /* ce întoarce apelul în program */
    return 0;                             /* fără eroare */
}
// #endregion

// #region kcp
/*
 * În /sys/kern/syscalls.master, cu următorul număr liber (aici 332):
 *   332  STD  { ssize_t sys_kcp(const void *src, void *dst, size_t len); }
 * În /sys/kern/sys_generic.c:
 */
#define KCP_MAX 65536                     /* cât alocă kernelul cel mult la un apel */

int
sys_kcp(struct proc *p, void *v, register_t *retval)
{
    struct sys_kcp_args /* {
        syscallarg(const void *) src;
        syscallarg(void *) dst;
        syscallarg(size_t) len;
    } */ *uap = v;
    size_t len = SCARG(uap, len);
    char *kbuf;
    int error;

    if (len == 0) {
        *retval = 0;
        return 0;
    }
    if (len > KCP_MAX)                    /* nu alocăm oricât cere utilizatorul */
        len = KCP_MAX;                    /* copiere parțială, ca la write(2) */

    kbuf = malloc(len, M_TEMP, M_WAITOK);
    error = copyin(SCARG(uap, src), kbuf, len);
    if (error == 0)
        error = copyout(kbuf, SCARG(uap, dst), len);
    free(kbuf, M_TEMP, len);              /* și când a apărut o eroare */

    if (error == 0)
        *retval = len;                    /* numărul de octeți copiați */
    return error;                         /* 0 sau EFAULT */
}
// #endregion

// #region kconcat
#define KCONCAT_MAX 65536                 /* cât alocă kernelul cel mult */

int
sys_kconcat(struct proc *p, void *v, register_t *retval)
{
    struct sys_kconcat_args /* {
        syscallarg(char *) s1;
        syscallarg(char *) s2;
        syscallarg(char *) dst;
        syscallarg(size_t) len;
    } */ *uap = v;
    size_t len = SCARG(uap, len);
    size_t n1, n2;                        /* lungimi care includ '\0' */
    char *kbuf;
    int error;

    if (len == 0)
        return EINVAL;                    /* nu încape nici '\0' */
    if (len > KCONCAT_MAX)
        len = KCONCAT_MAX;
    kbuf = malloc(len, M_TEMP, M_WAITOK);

    error = copyinstr(SCARG(uap, s1), kbuf, len, &n1);
    if (error != 0)
        goto out;
    /* s2 începe peste '\0' de la sfârșitul lui s1 */
    error = copyinstr(SCARG(uap, s2), kbuf + n1 - 1, len - (n1 - 1), &n2);
    if (error != 0)
        goto out;                         /* ENAMETOOLONG: rezultatul nu încape */

    /* copiem doar ce am scris: n1 - 1 + n2 octeți, cu tot cu '\0' */
    error = copyout(kbuf, SCARG(uap, dst), n1 - 1 + n2);
    if (error == 0)
        *retval = n1 - 1 + n2 - 1;        /* lungimea, fără '\0' */
out:
    free(kbuf, M_TEMP, len);
    return error;
}
// #endregion

// Macheta lui syscall(2): tabela de apeluri, errno și -1.
typedef int apel_t(struct proc *, void *, register_t *);
static long apel(const char *nume, apel_t *f, long a, long b, long c, long d)
{
    static struct proc eu = { 1 };
    register_t arg[4] = { a, b, c, d }, rv = 0;
    int e = f(&eu, arg, &rv);
    if (blocuri != 0) { printf("memorie nealiberata\n"); exit(1); }
    if (e != 0) printf("%s: -1 %s\n", nume, e == EFAULT ? "EFAULT" : e == EINVAL ? "EINVAL" : e == ENAMETOOLONG ? "ENAMETOOLONG" : "?");
    else printf("%s: %ld\n", nume, (long)rv);
    return e ? -1 : rv;
}
#define A(x) ((long)(x))

int main(void)
{
    char *b = mmap(NULL, USER, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (b == MAP_FAILED) { perror("mmap"); return 1; }
    user = b;
    char *sfarsit = b + USER, *d = b + 500000;

    strcpy(b, "foo");
    apel("khello foo", sys_khello, A(b), 0, 0, 0);
    memset(b, 'a', 200); b[99] = 0;
    apel("khello 99", sys_khello, A(b), 0, 0, 0);
    b[99] = 'a'; b[100] = 0;
    apel("khello 100", sys_khello, A(b), 0, 0, 0);
    apel("khello NULL", sys_khello, 0, 0, 0, 0);
    memset(sfarsit - 3, 'z', 3);
    apel("khello neterminat", sys_khello, A(sfarsit - 3), 0, 0, 0);

    for (int i = 0; i < 200000; i++) b[i] = (char)(i * 7 + i / 251);
    memset(d, 1, 200000);
    apel("kcp 10", sys_kcp, A(b), A(d), 10, 0);
    printf("copiat bine: %d, restul neatins: %d\n", memcmp(b, d, 10) == 0, d[10] == 1);
    apel("kcp 0", sys_kcp, A(b), A(d), 0, 0);
    long r = apel("kcp 200000", sys_kcp, A(b), A(d), 200000, 0);
    printf("copiat bine: %d, restul neatins: %d\n", memcmp(b, d, r) == 0, d[r] == 1);
    apel("kcp -1", sys_kcp, A(b), A(d), -1, 0);
    apel("kcp sursa NULL", sys_kcp, 0, A(d), 10, 0);
    apel("kcp destinatie NULL", sys_kcp, A(b), 0, 10, 0);
    apel("kcp peste capat", sys_kcp, A(sfarsit - 5), A(d), 10, 0);
    memcpy(b, "abcdefgh", 8);
    apel("kcp suprapus", sys_kcp, A(b), A(b + 2), 6, 0);
    printf("%.8s\n", b);

    char *s1 = b + 1000, *s2 = b + 2000;
    strcpy(s1, "foo"); strcpy(s2, "bar");
    memset(d, '#', 20);
    apel("kconcat 20", sys_kconcat, A(s1), A(s2), A(d), 20);
    printf("%s, restul neatins: %d\n", d, d[7] == '#');
    apel("kconcat 7", sys_kconcat, A(s1), A(s2), A(d), 7);
    memset(d, '#', 20);
    for (int n = 6; n >= 0; n -= 2) apel("kconcat mic", sys_kconcat, A(s1), A(s2), A(d), n);
    printf("destinatie neatinsa: %d\n", d[0] == '#');
    *s1 = 0;
    apel("kconcat s1 gol", sys_kconcat, A(s1), A(s2), A(d), 4);
    printf("%s\n", d);
    *s2 = 0;
    apel("kconcat goale", sys_kconcat, A(s1), A(s2), A(d), 1);
    printf("gol: %d\n", d[0] == 0);
    apel("kconcat s2 NULL", sys_kconcat, A(s1), 0, A(d), 20);
    apel("kconcat dst NULL", sys_kconcat, A(s1), A(s2), 0, 20);
    strcpy(s1, "foo"); strcpy(s2, "bar");
    apel("kconcat len urias", sys_kconcat, A(s1), A(s2), A(d), -1);
    memset(b, 'q', 100000); b[65530] = 0; s2 = b + 99990; b[100000] = 0;
    apel("kconcat peste limita", sys_kconcat, A(b), A(s2), A(d), 200000);
    munmap(b, USER);
    return 0;
}
