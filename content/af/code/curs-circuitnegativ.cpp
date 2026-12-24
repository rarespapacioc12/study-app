// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 1e18;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<long long>> d(n + 1, vector<long long>(n + 1, INF));
    for (int i = 1; i <= n; ++i) d[i][i] = 0;
    for (long long u, v, c; m--;) {
        cin >> u >> v >> c;
        d[u][v] = min(d[u][v], c);
    }

    for (int k = 1; k <= n; ++k) {
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j <= n; ++j)
                if (d[i][k] < INF && d[k][j] < INF) d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
        for (int i = 1; i <= n; ++i)
            if (d[i][i] < 0) {           // ne oprim imediat: altfel valorile pot crește exponențial
                cout << "DA";
                return 0;
            }
    }
    cout << "NU";
}
// #endregion
