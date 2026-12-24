// Wrong: only checks the total height, forgets that odd heights need a 1.
// Fails e.g. on sample 3: prints 2 instead of 0.
#include <iostream>
using namespace std;

int main() {
    int r, c;
    cin >> r >> c;

    int total = 0;
    for (int i = 0; i < r * c; i++) {
        int x;
        cin >> x;
        total += x;
    }

    int k = 0;
    while ((k + 1) * (k + 2) / 2 <= total) {
        k++;
    }
    cout << k << endl;
    return 0;
}
