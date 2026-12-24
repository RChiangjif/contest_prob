/* every letter -> 5 bits: |T| = 5n */
#include <stdlib.h>
#define W 5

char* encode(char* s, int n)
{
    char* t = malloc(n * W + 1);
    for (int i = 0; i < n; ++i)
        for (int b = 0; b < W; ++b)
            t[i * W + b] = '0' + ((s[i] - 'a') >> (W - 1 - b) & 1);
    t[n * W] = '\0';
    return t;
}

char* decode(char* t, int n)
{
    char* ans = malloc(n + 1);
    for (int i = 0; i < n; ++i) {
        int v = 0;
        for (int b = 0; b < W; ++b)
            v = v * 2 + (t[i * W + b] - '0');
        ans[i] = 'a' + v;
    }
    ans[n] = '\0';
    return ans;
}
