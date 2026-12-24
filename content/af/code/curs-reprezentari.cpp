// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<pair<int, int>> muchii(m);
    for (auto& [x, y] : muchii) cin >> x >> y;

    vector<vector<int>> a(n + 1, vector<int>(n + 1)), L(n + 1);
    for (auto [x, y] : muchii) {
        a[x][y] = a[y][x] = 1;   // la un graf orientat: doar a[x][y]
        L[x].push_back(y);
        L[y].push_back(x);       // la un graf orientat: fără această linie
    }

    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) cout << a[i][j] << ' ';
        cout << '\n';
    }
    for (int i = 1; i <= n; ++i) {
        cout << i << ':';
        for (int j : L[i]) cout << ' ' << j;
        cout << '\n';
    }
}
// #endregion
