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
    int etape = 0;                       // etapele în care s-a schimbat ceva
    for (bool modificat = true; modificat && etape < n;) {
        modificat = false;
        for (auto [u, v, c] : arce)
            if (d[u] < INF && d[u] + c < d[v]) {
                d[v] = d[u] + c;
                modificat = true;
            }
        etape += modificat;
    }
    cout << etape;                       // n înseamnă circuit negativ accesibil din s
}
// #endregion
