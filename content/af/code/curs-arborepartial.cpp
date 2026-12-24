// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> G(n + 1);
    for (int u, v; m--;) {
        cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }

    vector<int> tata(n + 1, -1);   // -1 = nevizitat
    queue<int> q;
    tata[1] = 0;
    q.push(1);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : G[u])
            if (tata[v] == -1) {
                tata[v] = u;
                q.push(v);
            }
    }
    for (int v = 2; v <= n; ++v) cout << tata[v] << ' ' << v << '\n';
}
// #endregion
