// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> tata, viz, ciclu;

void dfs(int u) {
    viz[u] = true;
    for (int v : G[u]) {
        if (!viz[v]) {
            tata[v] = u;
            cout << "arbore " << u << ' ' << v << '\n';
            dfs(v);
        } else if (v != tata[u] && viz[v] == 1) {   // v este gri, deci strămoș
            cout << "inapoi " << u << ' ' << v << '\n';
            if (ciclu.empty()) {
                for (int x = u; x != v; x = tata[x]) ciclu.push_back(x);
                ciclu.push_back(v);
                ciclu.push_back(u);
            }
        }
    }
    viz[u] = 2;   // terminat
}

int main() {
    int n, m;
    cin >> n >> m;
    G.resize(n + 1);
    tata.resize(n + 1);
    viz.resize(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    for (auto& vecini : G) sort(vecini.begin(), vecini.end());
    for (int i = 1; i <= n; ++i)
        if (!viz[i]) dfs(i);

    if (ciclu.empty()) cout << "fara ciclu\n";
    else {
        cout << "ciclu";
        for (int x : ciclu) cout << ' ' << x;
        cout << '\n';
    }
}
// #endregion
