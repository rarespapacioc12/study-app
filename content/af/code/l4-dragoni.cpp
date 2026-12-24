// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;
using Stare = pair<long long, int>;

int n;
vector<vector<pair<int, int>>> G;   // vecinii, sortați după lungimea muchiei
vector<int> dmax;                   // dmax[i] = cea mai lungă muchie pe care o zboară dragonul din i

// distanțele din start, zburând doar cu dragonul din start
vector<long long> cuUnDragon(int start) {
    vector<long long> d(n + 1, INF);
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    d[start] = 0;
    Q.push({0, start});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (du > d[u]) continue;
        for (auto [v, c] : G[u]) {
            if (c > dmax[start]) break;   // muchiile următoare sunt și mai lungi
            if (du + c < d[v]) {
                d[v] = du + c;
                Q.push({d[v], v});
            }
        }
    }
    return d;
}

int main() {
    ifstream fin("dragoni.in");
    ofstream fout("dragoni.out");

    int p, m;
    fin >> p >> n >> m;
    dmax.resize(n + 1);
    G.resize(n + 1);
    for (int i = 1; i <= n; ++i) fin >> dmax[i];
    for (int x, y, c; m--;) {
        fin >> x >> y >> c;
        G[x].push_back({y, c});
        G[y].push_back({x, c});
    }
    for (auto &vecini : G)
        sort(vecini.begin(), vecini.end(), [](auto a, auto b) { return a.second < b.second; });

    if (p == 1) {
        auto d = cuUnDragon(1);
        int best = 0;
        for (int i = 1; i <= n; ++i)
            if (d[i] != INF) best = max(best, dmax[i]);
        fout << best;
        return 0;
    }

    // arc i -> j = zborul de la i la j cu dragonul din i; Dijkstra pe aceste arce
    vector<long long> d(n + 1, INF);
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    d[1] = 0;
    Q.push({0, 1});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (du > d[u]) continue;
        if (u == n) break;
        auto zbor = cuUnDragon(u);
        for (int v = 1; v <= n; ++v) {
            if (zbor[v] != INF && du + zbor[v] < d[v]) {
                d[v] = du + zbor[v];
                Q.push({d[v], v});
            }
        }
    }
    fout << d[n];
}
// #endregion
