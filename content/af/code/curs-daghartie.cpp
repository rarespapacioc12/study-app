// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    vector<vector<pair<int, int>>> G(n + 1);
    vector<int> grad(n + 1);             // grade interne
    for (int x, y, c; m--;) {
        cin >> x >> y >> c;
        G[x].push_back({y, c});
        ++grad[y];
    }
    for (auto &vecini : G) sort(vecini.begin(), vecini.end());

    vector<int> sortare;                 // etapa 1: sortarea topologică
    queue<int> C;
    for (int i = 1; i <= n; ++i)
        if (!grad[i]) C.push(i);
    while (!C.empty()) {
        int u = C.front();
        C.pop();
        sortare.push_back(u);
        for (auto [v, c] : G[u])
            if (--grad[v] == 0) C.push(v);
    }
    for (int u : sortare) cout << u << ' ';
    cout << '\n';

    vector<long long> d(n + 1, INF);     // etapa 2: relaxarea în ordinea sortării
    vector<int> tata(n + 1);
    d[s] = 0;
    for (int u : sortare) {
        if (d[u] < INF)
            for (auto [v, c] : G[u])
                if (d[u] + c < d[v]) {
                    d[v] = d[u] + c;
                    tata[v] = u;
                }
        for (int i = 1; i <= n; ++i) {
            d[i] == INF ? cout << "inf" : cout << d[i];
            cout << '/' << tata[i] << ' ';
        }
        cout << '\n';
    }

    if (d[t] == INF) {
        cout << "nu exista drum";
        return 0;
    }
    vector<int> drum;
    for (int v = t; v; v = tata[v]) drum.push_back(v);
    for (int i = drum.size() - 1; i >= 0; --i) cout << drum[i] << ' ';
}
// #endregion
