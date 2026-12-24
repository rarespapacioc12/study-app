// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<bool> viz;

void dfs(int u) {
    viz[u] = true;
    for (int v : G[u])
        if (!viz[v]) dfs(v);
}

int main() {
    ifstream fin("dfs.in");
    ofstream fout("dfs.out");

    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    viz.resize(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }

    int componente = 0;
    for (int i = 1; i <= n; ++i) {
        if (!viz[i]) {
            ++componente;
            dfs(i);
        }
    }
    fout << componente;
}
// #endregion
