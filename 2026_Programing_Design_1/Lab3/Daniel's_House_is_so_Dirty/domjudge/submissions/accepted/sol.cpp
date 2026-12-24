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

    // k+1 is possible iff there are enough 1s for the odd heights
    // and the total height of the trash is large enough.
    int k = 0;
    while ((k + 2) / 2 <= one && (k + 1) * (k + 2) / 2 <= one + 2 * two) {
        k++;
    }
    cout << k << endl;
    return 0;
}
