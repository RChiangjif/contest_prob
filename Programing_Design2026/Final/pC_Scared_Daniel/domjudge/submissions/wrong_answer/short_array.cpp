// Wrong: stores the values in short, so different values that agree in the low 16 bits look equal.
#include <iostream>
using namespace std;

short a[100][100], g[100][100];

int main() {
    int n, m, r, c, t;
    cin >> n >> m >> r >> c >> t;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) { long long v; cin >> v; a[i][j] = (short)v; }
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) { long long v; cin >> v; g[i][j] = (short)v; }

    int k = 0;
    for (int i = 0; i + r <= n; i++)
        for (int j = 0; j + c <= m; j++) {
            int diff = 0;
            for (int x = 0; x < r; x++)
                for (int y = 0; y < c; y++)
                    if (a[i + x][j + y] != g[x][y]) diff++;
            if (diff <= t) k++;
        }
    cout << k << endl;
    return 0;
}
