// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> level, low;     // nivel 0 = nevizitat
vector<bool> isCut;

void dfs(int u, int parent) {
    level[u] = low[u] = level[parent] + 1;
    int children = 0;
    for (int v : G[u]) {
        if (v == parent) continue;
        if (level[v]) {
            low[u] = min(low[u], level[v]);
        } else {
            ++children;
            dfs(v, u);
            low[u] = min(low[u], low[v]);
            if (parent && low[v] >= level[u]) isCut[u] = true;
        }
    }
    if (!parent && children >= 2) isCut[u] = true;
}

int main() {
    ifstream fin("pamant.in");
    ofstream fout("pamant.out");
    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    level.resize(n + 1);
    low.resize(n + 1);
    isCut.resize(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }

    vector<int> first, cut;            // cel mai mic vârf din fiecare componentă; punctele critice
    for (int u = 1; u <= n; ++u)
        if (!level[u]) {
            first.push_back(u);
            dfs(u, 0);
        }
    for (int u = 1; u <= n; ++u)
        if (isCut[u]) cut.push_back(u);

    fout << first.size() << '\n';
    for (int u : first) fout << u << ' ';
    fout << '\n' << cut.size() << '\n';
    for (int u : cut) fout << u << ' ';
}
// #endregion
