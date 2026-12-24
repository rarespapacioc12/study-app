// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n, m, p;
vector<vector<int>> G;
vector<int> c;   // 0 = necolorat

bool coloreaza(int u) {
    if (u > n) return true;
    for (int x = 1; x <= p; ++x) {
        bool liber = true;
        for (int v : G[u]) liber = liber && c[v] != x;
        if (!liber) continue;
        c[u] = x;
        if (coloreaza(u + 1)) return true;
        c[u] = 0;
    }
    return false;
}

int main() {
    cin >> n >> m;
    G.resize(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    c.assign(n + 1, 0);
    for (p = 1; !coloreaza(1); ++p) {}
    cout << p << '\n';
    for (int i = 1; i <= n; ++i) cout << c[i] << ' ';
}
// #endregion
