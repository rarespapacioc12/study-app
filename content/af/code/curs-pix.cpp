// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<bool> viz;

int impare(int u) {   // câte vârfuri de grad impar are componenta lui u
    viz[u] = true;
    int r = G[u].size() % 2;
    for (int v : G[u])
        if (!viz[v]) r += impare(v);
    return r;
}

int main() {
    int n, m;
    cin >> n >> m;
    G.resize(n + 1);
    viz.resize(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }

    int total = 0, trasee = 0;
    for (int i = 1; i <= n; ++i) {
        if (viz[i] || G[i].empty()) continue;
        int k = impare(i);
        total += k;
        trasee += max(1, k / 2);
    }
    cout << "impare " << total << '\n';
    cout << "ridicari " << max(0, trasee - 1) << '\n';
    cout << "inchis " << (total == 0 && trasee <= 1 ? "DA" : "NU") << '\n';
}
// #endregion
