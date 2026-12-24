// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<array<int, 3>> E(m);   // cost, u, v
    for (auto& [c, u, v] : E) cin >> u >> v >> c;
    stable_sort(E.begin(), E.end(), [](auto& a, auto& b) { return a[0] < b[0]; });

    vector<int> r(n + 1);
    iota(r.begin(), r.end(), 0);
    int alese = 0, cost = 0;
    for (auto [c, u, v] : E) {
        if (alese == n - 1) break;
        cout << u << ' ' << v << ' ' << c;
        if (r[u] == r[v]) {
            cout << " NU\n";
            continue;
        }
        int r1 = r[u], r2 = r[v];
        for (int k = 1; k <= n; ++k)   // Reuneste, O(n)
            if (r[k] == r2) r[k] = r1;
        ++alese;
        cost += c;
        cout << " DA";
        for (int k = 1; k <= n; ++k) cout << ' ' << r[k];
        cout << '\n';
    }
    cout << cost << '\n';
}
// #endregion
