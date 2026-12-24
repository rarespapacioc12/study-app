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
    vector<bool> inQ(n + 1, true);
    d[s] = 0;
    for (int pas = 1; pas <= n; ++pas) {
        int u = 0;
        for (int i = 1; i <= n; ++i)   // extragerea minimului, O(n)
            if (inQ[i] && (u == 0 || d[i] < d[u])) u = i;
        inQ[u] = false;
        for (auto [v, c] : G[u])
            if (inQ[v] && c < d[v]) {
                d[v] = c;
                tata[v] = u;
            }
        cout << u << ':';
        for (int i = 1; i <= n; ++i)
            if (!inQ[i]) cout << " -";
            else if (d[i] == INF) cout << " inf/0";
            else cout << ' ' << d[i] << '/' << tata[i];
        cout << '\n';
    }
    cout << accumulate(d.begin() + 1, d.end(), 0) << '\n';
}
// #endregion
