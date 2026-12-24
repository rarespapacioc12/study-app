// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> G(n + 1);
    vector<int> deg(n + 1, 0);          // grade interne
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        ++deg[y];
    }

    queue<int> C;
    for (int v = 1; v <= n; ++v)
        if (deg[v] == 0) C.push(v);

    vector<int> order;
    while (!C.empty()) {
        int i = C.front();
        C.pop();
        order.push_back(i);
        for (int j : G[i])
            if (--deg[j] == 0) C.push(j);   // „eliminăm” arcul ij
    }

    if ((int)order.size() < n) {
        cout << "circuit\n";            // coada s-a golit prea devreme
    } else {
        for (int v : order) cout << v << ' ';
        cout << '\n';
    }
}
// #endregion
