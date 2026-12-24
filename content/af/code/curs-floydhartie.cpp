// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 1e18;

int n, m, x, y;
vector<vector<long long>> d;
vector<vector<int>> p;

void scrie(int k) {
    cout << "k=" << k << '\n';
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) d[i][j] == INF ? cout << "inf " : cout << d[i][j] << ' ';
        cout << '\n';
    }
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) cout << p[i][j] << ' ';
        cout << '\n';
    }
}

void drum(int i, int j) {
    if (i != j) drum(i, p[i][j]);
    cout << j << ' ';
}

int main() {
    cin >> n >> m >> x >> y;             // cerem și un drum minim de la x la y
    d.assign(n + 1, vector<long long>(n + 1, INF));
    p.assign(n + 1, vector<int>(n + 1));
    for (int i = 1; i <= n; ++i) d[i][i] = 0;
    for (int u, v, c; m--;) {
        cin >> u >> v >> c;
        d[u][v] = c;
        p[u][v] = u;
    }

    scrie(0);
    for (int k = 1; k <= n; ++k) {
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j <= n; ++j)
                if (d[i][k] < INF && d[k][j] < INF && d[i][k] + d[k][j] < d[i][j]) {
                    d[i][j] = d[i][k] + d[k][j];
                    p[i][j] = p[k][j];
                }
        scrie(k);
    }

    if (d[x][y] == INF) cout << "nu exista drum";
    else drum(x, y);
}
// #endregion
