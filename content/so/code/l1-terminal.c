// Sesiunea din Lab 1, refăcută în C: fiecare comandă devine unul sau mai multe apeluri de sistem.
// #region solutie
#include <dirent.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

static void moare(const char *ce) { perror(ce); exit(1); }

static void scrie(int fd, const char *b, size_t n)
{
    while (n > 0) {
        ssize_t w = write(fd, b, n);
        if (w < 0) moare("write");
        b += w; n -= w;
    }
}

static void pwd(void)
{
    char cale[PATH_MAX];
    if (getcwd(cale, sizeof cale) == NULL) moare("getcwd");
    printf("$ pwd\n%s\n", cale);
}

static void ls(void)
{
    struct dirent **v;
    int n = scandir(".", &v, NULL, alphasort);      // open, getdents, close
    if (n < 0) moare("scandir");
    printf("$ ls\n");
    for (int i = 0; i < n; i++) {
        if (v[i]->d_name[0] != '.') printf("%s ", v[i]->d_name);
        free(v[i]);
    }
    free(v);
    printf("\n");
}

// Copiază conținutul lui `din` în `in`; in == NULL înseamnă ieșirea standard.
static void copiaza(const char *din, const char *in)
{
    char buf[4096];
    ssize_t r;
    int s = open(din, O_RDONLY), d = STDOUT_FILENO;
    if (s < 0) moare(din);
    if (in != NULL && (d = open(in, O_WRONLY | O_CREAT | O_TRUNC, 0666)) < 0) moare(in);
    fflush(stdout);                                 // ce a tipărit printf iese înaintea lui write
    while ((r = read(s, buf, sizeof buf)) > 0) scrie(d, buf, r);
    if (r < 0) moare("read");
    close(s);
    if (in != NULL && close(d) < 0) moare("close");
}

int main(int argc, char *argv[])
{
    int fd;
    if (argc != 2) { fprintf(stderr, "utilizare: %s <folder existent>\n", argv[0]); return 1; }
    if (chdir(argv[1]) < 0) moare(argv[1]);

    pwd();
    printf("$ touch foo\n");
    if ((fd = open("foo", O_WRONLY | O_CREAT, 0666)) < 0) moare("foo");
    close(fd);
    ls();
    printf("$ cp foo bar\n");     copiaza("foo", "bar");                          ls();
    printf("$ mv bar baz\n");     if (rename("bar", "baz") < 0) moare("rename");  ls();
    printf("$ rm baz\n");         if (unlink("baz") < 0) moare("unlink");         ls();
    printf("$ mkdir test\n");     if (mkdir("test", 0777) < 0) moare("mkdir");
    printf("$ cd test/\n");       if (chdir("test/") < 0) moare("chdir");
    pwd();
    printf("$ cd ..\n");          if (chdir("..") < 0) moare("chdir");
    printf("$ rmdir test\n");     if (rmdir("test") < 0) moare("rmdir");
    printf("$ echo hello\n");     fflush(stdout); scrie(STDOUT_FILENO, "hello\n", 6);
    printf("$ echo hello > hello.txt\n");
    if ((fd = open("hello.txt", O_WRONLY | O_CREAT | O_TRUNC, 0666)) < 0) moare("hello.txt");
    scrie(fd, "hello\n", 6);
    if (close(fd) < 0) moare("close");
    printf("$ cat hello.txt\n");  copiaza("hello.txt", NULL);
    return 0;
}
// #endregion
