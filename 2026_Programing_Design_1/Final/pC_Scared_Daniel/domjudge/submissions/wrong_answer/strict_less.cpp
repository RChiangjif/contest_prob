// Wrong: counts a block only when it has fewer than t mismatches (should be at most t).
#include <iostream>
using namespace std;

int a[100][100], g[100][100];

int main() {
    int n, m, r, c, t;
    cin >> n >> m >> r >> c >> t;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) cin >> a[i][j];
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) cin >> g[i][j];

    int k = 0;
    for (int i = 0; i + r <= n; i++)
        for (int j = 0; j + c <= m; j++) {
            int diff = 0;
            for (int x = 0; x < r; x++)
                for (int y = 0; y < c; y++)
                    if (a[i + x][j + y] != g[x][y]) diff++;
            if (diff < t) k++;
        }
    cout << k << endl;
    return 0;
}
