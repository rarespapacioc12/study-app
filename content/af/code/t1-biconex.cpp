// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> level, low;            // nivel 0 = nevizitat
vector<vector<int>> components;
vector<int> st;                    // vârfuri vizitate, încă nerepartizate

void dfs(int u, int parent) {
    level[u] = low[u] = level[parent] + 1;
    st.push_back(u);
    for (int v : G[u]) {
        if (v == parent) continue;
        if (level[v]) {
            low[u] = min(low[u], level[v]);
        } else {
            dfs(v, u);
            low[u] = min(low[u], low[v]);
            if (low[v] >= level[u]) {   // subarborele lui v nu urcă deasupra lui u
                vector<int> c = {u};    // u rămâne pe stivă: poate fi și în alte componente
                int x;
                do {
                    x = st.back();
                    st.pop_back();
                    c.push_back(x);
                } while (x != v);
                sort(c.begin(), c.end());
                components.push_back(c);
            }
        }
    }
}

int main() {
    ifstream fin("biconex.in");
    ofstream fout("biconex.out");
    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    level.resize(n + 1);
    low.resize(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    for (int u = 1; u <= n; ++u)
        if (!level[u]) dfs(u, 0);

    fout << components.size() << '\n';
    for (const auto& c : components) {
        for (int u : c) fout << u << ' ';
        fout << '\n';
    }
}
// #endregion
