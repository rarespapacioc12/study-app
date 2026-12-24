// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 1e18;

int main() {
    int n, m, K;
    cin >> n >> m >> K;                  // afișăm matricea D(K)
    vector<vector<long long>> d(n + 1, vector<long long>(n + 1, INF));
    for (int i = 1; i <= n; ++i) d[i][i] = 0;
    for (int u, v, c; m--;) {
        cin >> u >> v >> c;
        d[u][v] = c;
    }

    for (int k = 1; k <= K; ++k) {
        auto nou = d;                    // două matrice, exact ca în recurență
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j <= n; ++j)
                if (d[i][k] < INF && d[k][j] < INF) nou[i][j] = min(d[i][j], d[i][k] + d[k][j]);
        d = nou;
    }

    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) d[i][j] == INF ? cout << "inf " : cout << d[i][j] << ' ';
        cout << '\n';
    }
}
// #endregion
