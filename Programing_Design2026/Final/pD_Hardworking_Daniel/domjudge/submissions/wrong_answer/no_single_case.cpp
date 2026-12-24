// Wrong: always prints at least 2, forgetting schedules that are all 0 or all 1.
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
    cout << max(2, seg - 2 * k) << endl;
    return 0;
}
