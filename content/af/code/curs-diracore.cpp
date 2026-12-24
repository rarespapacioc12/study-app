// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Verifică ipotezele teoremelor lui Dirac și Ore pentru un graf neorientat simplu.
int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<bool>> a(n + 1, vector<bool>(n + 1));
    vector<int> grad(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        a[x][y] = a[y][x] = true;
        ++grad[x];
        ++grad[y];
    }
    bool dirac = n >= 3, ore = n >= 3;
    for (int x = 1; x <= n; ++x) {
        if (2 * grad[x] < n) dirac = false;    // 2 * grad evită împărțirea n / 2 pe întregi
        for (int y = x + 1; y <= n; ++y)
            if (!a[x][y] && grad[x] + grad[y] < n) ore = false;
    }
    cout << "Dirac: " << (dirac ? "da" : "nu") << '\n';
    cout << "Ore: " << (ore ? "da" : "nu") << '\n';
}
// #endregion
