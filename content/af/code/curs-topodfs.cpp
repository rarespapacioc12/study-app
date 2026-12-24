// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> d, f;        // momentul descoperirii și al terminării; 0 = încă nu
list<int> sorted_;
int timer_ = 0;
bool circuit = false;

void dfs(int u) {
    d[u] = ++timer_;
    for (int v : G[u]) {
        if (!d[v]) dfs(v);
        else if (!f[v]) circuit = true;   // v este în lucru: arc de întoarcere
    }
    f[u] = ++timer_;
    sorted_.push_front(u);                // inserare în capul listei, la terminare
}

int main() {
    int n, m;
    cin >> n >> m;
    G.resize(n + 1);
    d.resize(n + 1);
    f.resize(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
    }
    for (int u = 1; u <= n; ++u)
        if (!d[u]) dfs(u);

    for (int u = 1; u <= n; ++u) cout << d[u] << '/' << f[u] << ' ';
    cout << '\n';
    if (circuit) cout << "circuit";
    else for (int u : sorted_) cout << u << ' ';
    cout << '\n';
}
// #endregion
