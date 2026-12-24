// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> parent_, disc, low;     // disc = numărul de ordine al descoperirii
vector<bool> isCut;
vector<pair<int, int>> bridges;
int counter_ = 0;

void dfs(int u) {
    disc[u] = low[u] = ++counter_;
    int children = 0;
    for (int v : G[u]) {
        if (!disc[v]) {
            parent_[v] = u;
            ++children;
            dfs(v);
            low[u] = min(low[u], low[v]);
            if (parent_[u] != -1 && low[v] >= disc[u]) isCut[u] = true;
            if (low[v] > disc[u]) bridges.push_back({u, v});
        } else if (v != parent_[u]) {
            low[u] = min(low[u], disc[v]);
        }
    }
    if (parent_[u] == -1 && children >= 2) isCut[u] = true;
}

int main() {
    int n, m;
    cin >> n >> m;
    G.resize(n + 1);
    parent_.assign(n + 1, -1);
    disc.resize(n + 1);
    low.resize(n + 1);
    isCut.resize(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    for (auto& a : G) sort(a.begin(), a.end());
    for (int u = 1; u <= n; ++u)
        if (!disc[u]) dfs(u);

    cout << "parinte:";
    for (int u = 1; u <= n; ++u) cout << ' ' << parent_[u];
    cout << "\ndisc:";
    for (int u = 1; u <= n; ++u) cout << ' ' << disc[u];
    cout << "\nlow:";
    for (int u = 1; u <= n; ++u) cout << ' ' << low[u];
    cout << "\npuncte critice:";
    for (int u = 1; u <= n; ++u) if (isCut[u]) cout << ' ' << u;
    cout << "\nmuchii critice:";
    for (auto [u, v] : bridges) cout << ' ' << u << '-' << v;
    cout << '\n';
}
// #endregion
