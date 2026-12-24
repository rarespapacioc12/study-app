// #region solutie
#include <bits/stdc++.h>
using namespace std;

long long prim(const vector<vector<pair<int, int>>>& G, int s) {
    vector<bool> inArbore(G.size(), false);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> q;   // (cost, vârf)
    q.push({0, s});
    long long cost = 0;
    while (!q.empty()) {
        auto [c, u] = q.top();
        q.pop();
        if (inArbore[u]) continue;   // intrare veche
        inArbore[u] = true;
        cost += c;
        for (auto [v, w] : G[u])
            if (!inArbore[v]) q.push({w, v});
    }
    return cost;
}

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> G(n + 1);
    for (int u, v, c; m--;) {
        cin >> u >> v >> c;
        G[u].push_back({v, c});
        G[v].push_back({u, c});
    }
    for (int s = 1; s <= n; ++s) cout << prim(G, s) << ' ';
}
// #endregion
