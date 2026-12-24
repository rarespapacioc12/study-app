// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G, GT;
vector<bool> vis;
vector<int> order;    // vârfurile în ordinea terminării
vector<int> comp;     // numărul componentei, în ordine topologică

void dfs(int u) {
    vis[u] = true;
    for (int v : G[u])
        if (!vis[v]) dfs(v);
    order.push_back(u);
}

void dfsT(int u, int c) {
    comp[u] = c;
    for (int v : GT[u])
        if (!comp[v]) dfsT(v, c);
}

int main() {
    ifstream fin("drumuri.in");
    ofstream fout("drumuri.out");
    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    GT.resize(n + 1);
    vis.resize(n + 1);
    comp.resize(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
        GT[y].push_back(x);
    }

    for (int u = 1; u <= n; ++u)
        if (!vis[u]) dfs(u);
    int K = 0;
    for (int i = n - 1; i >= 0; --i)
        if (!comp[order[i]]) dfsT(order[i], ++K);   // componentele apar în ordine topologică

    // cel mai apropiat succesor și predecesor direct al fiecărei componente
    vector<int> nextC(K + 2, K + 1), prevC(K + 2, 0);
    for (int u = 1; u <= n; ++u)
        for (int v : G[u])
            if (comp[u] != comp[v]) {
                nextC[comp[u]] = min(nextC[comp[u]], comp[v]);
                prevC[comp[v]] = max(prevC[comp[v]], comp[u]);
            }

    vector<bool> good(K + 2, true);
    // toate componentele dinainte ajung în i <=> au un succesor direct cel mult i
    for (int i = 1, far = 0; i <= K; ++i) {
        if (far > i) good[i] = false;
        far = max(far, nextC[i]);
    }
    // i ajunge în toate cele de după <=> ele au un predecesor direct cel puțin i
    for (int i = K, far = K + 1; i >= 1; --i) {
        if (far < i) good[i] = false;
        far = min(far, prevC[i]);
    }

    vector<int> ans;
    for (int u = 1; u <= n; ++u)
        if (good[comp[u]]) ans.push_back(u);
    fout << ans.size() << '\n';
    for (int u : ans) fout << u << ' ';
}
// #endregion
