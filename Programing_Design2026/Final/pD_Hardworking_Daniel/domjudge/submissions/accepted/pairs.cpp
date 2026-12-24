// Brute force: in each operation, for every i with s[i] != s[i+1], extend l to
// the left from i and r to the right from i+1, reverse [l, r], count the
// segments again, and keep the best result. Total: O(k * n^2).
#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int countSegments(const string &s) {
    int seg = 1;
    for (int i = 0; i + 1 < (int)s.size(); i++)
        if (s[i] != s[i + 1]) seg++;
    return seg;
}

int main() {
    int n, k;
    string s;
    cin >> n >> k >> s;

    while (k--) {
        string best = s;
        int bestSeg = countSegments(s);

        for (int i = 0; i + 1 < n; i++) {
            if (s[i] == s[i + 1]) continue;

            int l = i, r = i + 1;
            while (l > 0 && s[l - 1] == s[i]) l--;
            while (r + 1 < n && s[r + 1] == s[i + 1]) r++;

            string t = s;
            reverse(t.begin() + l, t.begin() + r + 1);
            int seg = countSegments(t);
            if (seg < bestSeg) {
                bestSeg = seg;
                best = t;
            }
        }
        s = best;
    }

    cout << countSegments(s) << endl;
    return 0;
}
