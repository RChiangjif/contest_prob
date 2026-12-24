#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int main() {
    int n, k;
    string s;
    cin >> n >> k >> s;

    int seg = 1;
    for (int i = 1; i < n; i++)
        if (s[i] != s[i - 1]) seg++;

    // One reversal removes at most 2 boundaries, and it can always remove 2
    // while there are at least 3 of them. With both 0 and 1 present, 2 segments are the minimum.
    if (seg == 1) cout << 1 << endl;
    else cout << max(2, seg - 2 * k) << endl;
    return 0;
}
