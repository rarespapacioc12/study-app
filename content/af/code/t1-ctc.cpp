// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G, GT, components;
vector<bool> vis;
vector<int> order;   // vârfurile, în ordinea terminării în G

void dfs(int u) {
    vis[u] = true;
    for (int v : G[u])
        if (!vis[v]) dfs(v);
    order.push_back(u);
}

void dfsT(int u) {
    vis[u] = true;
    components.back().push_back(u);
    for (int v : GT[u])
        if (!vis[v]) dfsT(v);
}

int main() {
    ifstream fin("ctc.in");
    ofstream fout("ctc.out");
    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    GT.resize(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
        GT[y].push_back(x);
    }

    vis.assign(n + 1, false);
    for (int u = 1; u <= n; ++u)
        if (!vis[u]) dfs(u);

    vis.assign(n + 1, false);
    for (int i = n - 1; i >= 0; --i)       // descrescător după timpul de terminare
        if (!vis[order[i]]) {
            components.push_back({});
            dfsT(order[i]);                // un arbore în GT = o componentă
        }

    fout << components.size() << '\n';
    for (const auto& c : components) {
        for (int u : c) fout << u << ' ';
        fout << '\n';
    }
}
// #endregion
