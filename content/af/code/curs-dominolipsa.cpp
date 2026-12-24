// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int m, n, l1, c1, l2, c2;   // tabla și cele două pătrățele eliminate
    cin >> m >> n >> l1 >> c1 >> l2 >> c2;

    bool acoperibila;
    if (min(m, n) == 1) {   // o singură linie: fiecare bucată rămasă trebuie să fie pară
        int a = l1 + c1 - 1, b = l2 + c2 - 1;
        if (a > b) swap(a, b);
        acoperibila = (a - 1) % 2 == 0 && (b - a - 1) % 2 == 0 && (m * n - b) % 2 == 0;
    } else {
        bool culoriDiferite = (l1 + c1) % 2 != (l2 + c2) % 2;
        acoperibila = m * n % 2 == 0 && culoriDiferite;
    }
    cout << (acoperibila ? "DA" : "NU") << '\n';
}
// #endregion
