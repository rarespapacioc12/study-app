// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int n, m, s, t;
vector<vector<pair<int, int>>> G;
vector<bool> viz;
vector<int> sortare;

void df(int u) {
    viz[u] = true;
    for (auto [v, c] : G[u])
        if (!viz[v]) df(v);
    sortare.push_back(u);   // u este finalizat
}

int main() {
    cin >> n >> m >> s >> t;
    G.resize(n + 1);
    viz.resize(n + 1);
    for (int x, y, c; m--;) {
        cin >> x >> y >> c;
        G[x].push_back({y, c});
    }
    for (auto &vecini : G) sort(vecini.begin(), vecini.end());

    df(s);                                       // ajung vârfurile accesibile din s
    reverse(sortare.begin(), sortare.end());     // descrescător după timpul de finalizare

    vector<long long> d(n + 1, INF);
    vector<int> tata(n + 1);
    d[s] = 0;
    for (int u : sortare)
        for (auto [v, c] : G[u])
            if (d[u] + c < d[v]) {
                d[v] = d[u] + c;
                tata[v] = u;
            }

    for (int u : sortare) cout << u << ' ';
    cout << '\n';
    for (int i = 1; i <= n; ++i) d[i] == INF ? cout << "inf " : cout << d[i] << ' ';
    cout << '\n';
    for (int i = 1; i <= n; ++i) cout << tata[i] << ' ';
    cout << '\n';

    if (d[t] == INF) {
        cout << "nu exista drum";
        return 0;
    }
    vector<int> drum;
    for (int v = t; v; v = tata[v]) drum.push_back(v);
    for (int i = drum.size() - 1; i >= 0; --i) cout << drum[i] << ' ';
}
// #endregion
