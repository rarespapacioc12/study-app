// #region solutie
#include <bits/stdc++.h>
using namespace std;

const int INF = 1e9;

int main() {
    ifstream fin("camionas.in");
    ofstream fout("camionas.out");

    int n, m, g;
    fin >> n >> m >> g;
    vector<vector<pair<int, int>>> G(n + 1);
    for (int x, y, latime; m--;) {
        fin >> x >> y >> latime;
        int cost = latime < g;   // 1 dacă drumul se deteriorează, altfel 0
        G[x].push_back({y, cost});
        G[y].push_back({x, cost});
    }

    using Stare = pair<int, int>;
    vector<int> d(n + 1, INF);
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    d[1] = 0;
    Q.push({0, 1});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (du > d[u]) continue;   // intrare veche
        for (auto [v, cost] : G[u]) {
            if (du + cost < d[v]) {
                d[v] = du + cost;
                Q.push({d[v], v});
            }
        }
    }

    fout << d[n];
}
// #endregion
