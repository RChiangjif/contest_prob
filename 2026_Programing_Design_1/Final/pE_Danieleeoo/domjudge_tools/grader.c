/* Judge main() for Danieleeoo. Input: the limit k (|T| <= k*n), then S.
   encode() runs in a child process and decode() in the parent, so global
   variables set by encode() are not visible to decode(). */
#include <stdio.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

char* encode(char* s, int n);
char* decode(char* t, int n);

static char msg[100005], bits[800010];

int main(void)
{
    int k, n, fd[2], status;
    if (pipe(fd) != 0) return 1;
    pid_t pid = fork();
    if (pid < 0) return 1;

    if (pid == 0) {                 /* child: the only process that reads S */
        close(fd[0]);
        FILE* out = fdopen(fd[1], "w");
        if (!out || scanf("%d %100000s", &k, msg) != 2) _exit(1);
        n = (int)strlen(msg);
        char* r = encode(msg, n);
        fprintf(out, "%d %d %s", k, n, r ? r : "");
        fclose(out);
        _exit(0);                   /* drops anything encode() printed */
    }

    close(fd[1]);
    fclose(stdin);
    FILE* in = fdopen(fd[0], "r");
    if (!in) return 1;
    int got = fscanf(in, "%d %d%*1[ ]%800008[^\n]", &k, &n, bits);
    while (fgetc(in) != EOF) {}
    fclose(in);
    waitpid(pid, &status, 0);
    if (!WIFEXITED(status) || WEXITSTATUS(status) != 0) return 1;  /* encode crashed */

    if (got != 3 || strspn(bits, "01") != strlen(bits)) {
        puts("INVALID: T must contain only the characters 0 and 1");
        return 0;
    }
    if (strlen(bits) > (size_t)k * (size_t)n) {
        printf("TOO LONG: |T| = %zu, limit = %d * %d\n", strlen(bits), k, n);
        return 0;
    }
    char* ans = decode(bits, n);
    puts(ans ? ans : "INVALID: decode returned NULL");
    return 0;
}
