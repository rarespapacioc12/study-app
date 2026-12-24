// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, s;
    cin >> n >> m >> s;
    vector<vector<pair<int, int>>> G(n + 1);   // (vecin, cost)
    for (int u, v, c; m--;) {
        cin >> u >> v >> c;
        G[u].push_back({v, c});
        G[v].push_back({u, c});
    }

    const int INF = INT_MAX;
    vector<int> d(n + 1, INF), tata(n + 1, 0);
    vector<bool> inArbore(n + 1, false);
    set<pair<int, int>> Q;   // (d[v], v), cu minimul la început
    d[s] = 0;
    Q.insert({0, s});
    long long cost = 0;
    while (!Q.empty()) {
        int u = Q.begin()->second;
        Q.erase(Q.begin());
        inArbore[u] = true;
        cost += d[u];
        for (auto [v, c] : G[u])
            if (!inArbore[v] && c < d[v]) {
                Q.erase({d[v], v});   // actualizează Q
                d[v] = c;
                tata[v] = u;
                Q.insert({d[v], v});
            }
    }
    cout << cost << '\n';
    for (int v = 1; v <= n; ++v)
        if (v != s) cout << v << ' ' << tata[v] << '\n';
}
// #endregion
