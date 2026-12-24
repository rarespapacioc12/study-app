// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Închiderea unui graf: adăugăm muchia xy cât timp x, y sunt neadiacente și d(x) + d(y) >= n.
int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<bool>> a(n + 1, vector<bool>(n + 1));
    vector<int> grad(n + 1);
    for (int i = 0, x, y; i < m; ++i) {
        cin >> x >> y;
        a[x][y] = a[y][x] = true;
        ++grad[x];
        ++grad[y];
    }
    bool schimbat = true;
    while (schimbat) {
        schimbat = false;
        for (int x = 1; x <= n; ++x)
            for (int y = x + 1; y <= n; ++y)
                if (!a[x][y] && grad[x] + grad[y] >= n) {
                    a[x][y] = a[y][x] = true;
                    ++grad[x];
                    ++grad[y];
                    ++m;
                    cout << "adaug " << x << ' ' << y << '\n';
                    schimbat = true;
                }
    }
    cout << (m == n * (n - 1) / 2 ? "inchiderea este graf complet\n" : "inchiderea nu este graf complet\n");
}
// #endregion
