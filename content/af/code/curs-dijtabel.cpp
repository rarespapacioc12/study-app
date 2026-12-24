// #region solutie
#include <bits/stdc++.h>
using namespace std;

const int INF = 1e9;

// Intrare: n m s t, apoi m arce (x y cost). Afișează tabelul d/tata după fiecare selectare și un drum minim s-t.
int main() {
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    vector<vector<pair<int, int>>> G(n + 1);
    for (int x, y, c; m--;) {
        cin >> x >> y >> c;
        G[x].push_back({y, c});
    }

    vector<int> d(n + 1, INF), tata(n + 1, 0), selectat(n + 1, 0);
    d[s] = 0;
    auto scrie = [&] {
        for (int v = 1; v <= n; ++v) {
            if (selectat[v]) cout << " -";
            else cout << ' ' << (d[v] == INF ? "inf" : to_string(d[v])) << '/' << tata[v];
        }
        cout << '\n';
    };
    cout << "start:";
    scrie();

    for (int pas = 1; pas <= n; ++pas) {
        int u = 0;
        for (int v = 1; v <= n; ++v)
            if (!selectat[v] && (u == 0 || d[v] < d[u])) u = v;
        if (d[u] == INF) break;             // restul vârfurilor sunt inaccesibile
        selectat[u] = 1;
        for (auto [v, c] : G[u]) {
            if (d[u] + c < d[v]) {
                d[v] = d[u] + c;
                tata[v] = u;
            }
        }
        cout << u << ':';
        scrie();
    }

    if (d[t] == INF) {
        cout << "nu exista drum\n";
        return 0;
    }
    vector<int> drum;
    for (int v = t; v; v = tata[v]) drum.push_back(v);
    cout << d[t] << ':';
    for (int i = drum.size() - 1; i >= 0; --i) cout << ' ' << drum[i];
    cout << '\n';
}
// #endregion
