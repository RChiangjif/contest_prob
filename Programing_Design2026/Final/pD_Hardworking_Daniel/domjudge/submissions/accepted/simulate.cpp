// Really performs the reversals: while there are at least 3 boundaries,
// reverse between the 1st and the 3rd boundary (removes 2); with 2 boundaries,
// reverse the suffix after the 1st boundary (removes 1).
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
    int n, k;
    string s;
    cin >> n >> k >> s;

    for (int op = 0; op < k; op++) {
        vector<int> b;  // b holds i where s[i] != s[i+1]
        for (int i = 0; i + 1 < n && b.size() < 3; i++)
            if (s[i] != s[i + 1]) b.push_back(i);
        if (b.size() >= 3) reverse(s.begin() + b[0] + 1, s.begin() + b[2] + 1);
        else if (b.size() == 2) reverse(s.begin() + b[0] + 1, s.end());
        else break;  // the remaining operations use l = r
    }

    int seg = 1;
    for (int i = 1; i < n; i++)
        if (s[i] != s[i - 1]) seg++;
    cout << seg << endl;
    return 0;
}
