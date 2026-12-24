// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Condiții necesare de planaritate pentru un graf simplu conex cu n > 2:
// m <= 3n - 6, iar dacă graful este bipartit, m <= 2n - 4.
int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> G(n + 1);
    for (int i = 0, x, y; i < m; ++i) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    vector<int> cul(n + 1, -1);
    bool bipartit = true;
    for (int s = 1; s <= n; ++s) {
        if (cul[s] != -1) continue;
        cul[s] = 0;
        queue<int> q;
        q.push(s);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (int v : G[u])
                if (cul[v] == -1) cul[v] = 1 - cul[u], q.push(v);
                else if (cul[v] == cul[u]) bipartit = false;
        }
    }
    int limita = bipartit ? 2 * n - 4 : 3 * n - 6;
    cout << "m = " << m << ", limita = " << limita << (bipartit ? " (bipartit)\n" : "\n");
    cout << (n > 2 && m > limita ? "sigur neplanar\n" : "nu putem decide\n");
}
// #endregion
