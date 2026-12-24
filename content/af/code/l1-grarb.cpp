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
    ifstream fin("grarb.in");
    ofstream fout("grarb.out");

    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    viz.resize(n + 1);
    for (int i = 0, x, y; i < m; ++i) {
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

    // o pădure cu n vârfuri și c componente are n - c muchii
    fout << m - (n - componente) << '\n' << componente - 1;
}
// #endregion
