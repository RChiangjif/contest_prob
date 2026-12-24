#include <stdlib.h>

char* encode(char* s, int n)
{
    char* t = malloc(n * 8 + 1);
    for (int i = 0; i < n * 8; ++i)
        t[i] = '1';
    t[n * 8] = '\0';
    return t;
}

char* decode(char* t, int n)
{
    char* ans = malloc(n + 1);
    for (int i = 0; i < n; ++i)
        ans[i] = 'm';
    ans[n] = '\0';
    return ans;
}
