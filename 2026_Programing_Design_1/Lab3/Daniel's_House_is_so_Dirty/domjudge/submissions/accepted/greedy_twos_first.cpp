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

    // Make the trees in order, using as many 2s as possible.
    int k = 0;
    while (true) {
        int h = k + 1;
        int useTwo = min(two, h / 2);
        int useOne = h - 2 * useTwo;
        if (useOne > one) break;
        two -= useTwo;
        one -= useOne;
        k = h;
    }
    cout << k << endl;
    return 0;
}
