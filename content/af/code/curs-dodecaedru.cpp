// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<vector<int>> G;
vector<int> ciclu{1};
vector<bool> viz;

bool extinde() {   // prelungește lanțul elementar care pornește din 1
    int u = ciclu.back();
    if ((int)ciclu.size() == n) return count(G[u].begin(), G[u].end(), 1) > 0;
    for (int v : G[u]) {
        if (viz[v]) continue;
        viz[v] = true;
        ciclu.push_back(v);
        if (extinde()) return true;
        ciclu.pop_back();
        viz[v] = false;
    }
    return false;
}

int main() {
    cin >> n >> m;
    G.resize(n + 1);
    viz.resize(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    viz[1] = true;
    if (n < 3 || !extinde()) {
        cout << "NU\n";
        return 0;
    }
    for (int x : ciclu) cout << x << ' ';
    cout << 1 << '\n';
}
// #endregion
