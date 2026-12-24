// Same brute force, but stops counting a block once it has more than t mismatches.
#include <cstdio>

int a[105][105], g[105][105];

int main() {
    int n, m, r, c, t;
    scanf("%d %d %d %d %d", &n, &m, &r, &c, &t);
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) scanf("%d", &a[i][j]);
    for (int i = 1; i <= r; i++)
        for (int j = 1; j <= c; j++) scanf("%d", &g[i][j]);

    int k = 0;
    for (int i = 1; i <= n - r + 1; i++) {
        for (int j = 1; j <= m - c + 1; j++) {
            int diff = 0;
            for (int x = 1; x <= r && diff <= t; x++)
                for (int y = 1; y <= c && diff <= t; y++)
                    if (a[i + x - 1][j + y - 1] != g[x][y]) diff++;
            if (diff <= t) k++;
        }
    }
    printf("%d\n", k);
    return 0;
}
