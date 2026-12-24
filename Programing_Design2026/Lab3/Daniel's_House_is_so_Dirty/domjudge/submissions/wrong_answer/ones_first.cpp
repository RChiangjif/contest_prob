// Wrong: uses as many 1s as possible in each tree (keeping parity right).
// Fails e.g. on "1 5 / 1 1 1 2 2": answer 3, this prints 2.
#include <algorithm>
#include <iostream>
using namespace std;

int main() {
    int r, c;
    cin >> r >> c;

    int one = 0, two = 0;
    for (int i = 0; i < r * c; i++) {
        int x;
        cin >> x;
        if (x == 1) one++;
        else if (x == 2) two++;
    }

    int k = 0;
    while (true) {
        int h = k + 1;
        int useOne = min(one, h);
        if ((h - useOne) % 2 != 0) useOne--;
        int useTwo = (h - useOne) / 2;
        if (useOne < 0 || useTwo > two) break;
        one -= useOne;
        two -= useTwo;
        k = h;
    }
    cout << k << endl;
    return 0;
}
