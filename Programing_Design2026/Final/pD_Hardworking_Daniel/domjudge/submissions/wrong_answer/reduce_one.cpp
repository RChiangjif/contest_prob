// Wrong: thinks one reversal removes only one segment.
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
    if (seg == 1) cout << 1 << endl;
    else cout << max(2, seg - k) << endl;
    return 0;
}
