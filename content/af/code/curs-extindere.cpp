// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> d(n + 1);
    for (int i = 1; i <= n; ++i) cin >> d[i];

    vector<pair<int, int>> edges;
    bool ok = true;
    for (int i = 1; i <= n && ok; ++i) {       // eliminăm x_i în ordinea indicilor, nu a gradelor
        vector<int> rest(n - i);
        iota(rest.begin(), rest.end(), i + 1);
        stable_sort(rest.begin(), rest.end(), [&](int a, int b) { return d[a] > d[b]; });
        if (d[i] > (int)rest.size()) ok = false;
        for (int k = 0; k < d[i] && ok; ++k) { // vecinii: tot cei cu gradele cele mai mari
            edges.push_back({i, rest[k]});
            if (--d[rest[k]] < 0) ok = false;
        }
    }

    cout << (ok ? "DA\n" : "NU\n");
    if (ok)
        for (auto [x, y] : edges) cout << x << ' ' << y << '\n';
}
// #endregion
