// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

struct Arc { int u, v; long long c; };

int main() {
    int n, m, s;
    cin >> n >> m >> s;
    vector<Arc> arce(m);
    for (auto &[u, v, c] : arce) cin >> u >> v >> c;

    vector<long long> d(n + 1, INF);
    d[s] = 0;
    for (int etapa = 1; etapa <= n - 1; ++etapa) {
        bool modificat = false;
        for (auto [u, v, c] : arce)
            if (d[u] < INF && d[u] + c < d[v]) {
                d[v] = d[u] + c;
                modificat = true;
            }
        for (int i = 1; i <= n; ++i) d[i] == INF ? cout << "inf " : cout << d[i] << ' ';
        cout << '\n';
        if (!modificat) break;   // nicio etichetă nu se mai schimbă
    }
}
// #endregion
