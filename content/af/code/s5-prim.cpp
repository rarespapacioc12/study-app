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

    vector<bool> inArbore(n + 1, false);
    set<tuple<int, int, int>> muchii;   // (cost, vârf nou, vârf din arbore)
    auto adauga = [&](int u) {
        inArbore[u] = true;
        for (auto [v, c] : G[u])
            if (!inArbore[v]) muchii.insert({c, v, u});
    };
    adauga(s);
    int cost = 0;
    while (!muchii.empty()) {
        auto [c, v, u] = *muchii.begin();
        muchii.erase(muchii.begin());
        if (inArbore[v]) continue;      // ambele capete sunt deja în arbore
        cout << u << ' ' << v << ' ' << c << '\n';
        cost += c;
        adauga(v);
    }
    cout << cost << '\n';
}
// #endregion
