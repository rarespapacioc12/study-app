// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Intrare: n m s, apoi m muchii. Afișează distanțele (număr de muchii) și vectorul tata.
int main() {
    int n, m, s;
    cin >> n >> m >> s;
    vector<vector<int>> G(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    for (auto &vecini : G) sort(vecini.begin(), vecini.end());

    vector<int> d(n + 1, -1), tata(n + 1, 0);
    queue<int> Q;
    d[s] = 0;
    Q.push(s);
    while (!Q.empty()) {
        int u = Q.front();
        Q.pop();
        for (int v : G[u]) {
            if (d[v] == -1) {
                d[v] = d[u] + 1;
                tata[v] = u;
                Q.push(v);
            }
        }
    }

    for (int v = 1; v <= n; ++v) cout << d[v] << ' ';
    cout << '\n';
    for (int v = 1; v <= n; ++v) cout << tata[v] << ' ';
}
// #endregion
