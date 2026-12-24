// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> d(n + 1, vector<int>(n + 1));   // matricea de adiacență
    for (int u, v; m--;) {
        cin >> u >> v;
        d[u][v] = 1;
    }

    for (int k = 1; k <= n; ++k)
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j <= n; ++j)
                d[i][j] = d[i][j] || (d[i][k] && d[k][j]);

    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) cout << d[i][j] << ' ';
        cout << '\n';
    }
}
// #endregion
