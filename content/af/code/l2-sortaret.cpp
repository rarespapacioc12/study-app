// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<bool> vis;
vector<int> finished;   // vârfurile, în ordinea terminării

void dfs(int u) {
    vis[u] = true;
    for (int v : G[u])
        if (!vis[v]) dfs(v);
    finished.push_back(u);
}

int main() {
    ifstream fin("sortaret.in");
    ofstream fout("sortaret.out");
    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    vis.resize(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
    }

    for (int u = 1; u <= n; ++u)
        if (!vis[u]) dfs(u);

    // ultimul terminat este primul în sortare
    for (int i = n - 1; i >= 0; --i) fout << finished[i] << ' ';
}
// #endregion
