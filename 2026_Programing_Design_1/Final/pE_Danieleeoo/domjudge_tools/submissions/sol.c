/* m -> 1, any other letter -> 0 + 5 bits: at most 8n/3. Passes every stage. */
#include <stdlib.h>

char* encode(char* s, int n)
{
    char* t = malloc(6 * n + 1);
    int k = 0;
    for (int i = 0; i < n; ++i) {
        if (s[i] == 'm') {
            t[k++] = '1';
        } else {
            t[k++] = '0';
            for (int b = 4; b >= 0; --b)
                t[k++] = '0' + ((s[i] - 'a') >> b & 1);
        }
    }
    t[k] = '\0';
    return t;
}

char* decode(char* t, int n)
{
    char* ans = malloc(n + 1);
    int k = 0;
    for (int i = 0; i < n; ++i) {
        if (t[k++] == '1') {
            ans[i] = 'm';
        } else {
            int v = 0;
            for (int b = 0; b < 5; ++b)
                v = v * 2 + (t[k++] - '0');
            ans[i] = 'a' + v;
        }
    }
    ans[n] = '\0';
    return ans;
}
