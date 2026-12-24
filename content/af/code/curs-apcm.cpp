// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    int n, m, s;
    cin >> n >> m >> s;                  // graf neorientat conex, costuri pozitive
    vector<vector<pair<int, long long>>> G(n + 1);
    for (long long x, y, c; m--;) {
        cin >> x >> y >> c;
        G[x].push_back({y, c});
        G[y].push_back({x, c});
    }

    for (bool prim : {false, true}) {    // singura diferență: valoarea cu care comparăm d[v]
        vector<long long> d(n + 1, INF);
        vector<int> tata(n + 1);
        vector<bool> ales(n + 1);
        d[s] = 0;
        for (int pas = 1; pas <= n; ++pas) {
            int u = 0;
            for (int v = 1; v <= n; ++v)
                if (!ales[v] && (!u || d[v] < d[u])) u = v;
            ales[u] = true;
            for (auto [v, c] : G[u]) {
                long long nou = prim ? c : d[u] + c;
                if (!ales[v] && nou < d[v]) {
                    d[v] = nou;
                    tata[v] = u;
                }
            }
        }
        for (int v = 1; v <= n; ++v) cout << tata[v] << ' ';
        cout << '\n';
    }
}
// #endregion
