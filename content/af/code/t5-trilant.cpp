// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 1e18;   // 3 * INF încape în long long

int n;
vector<vector<pair<int, int>>> G;

pair<vector<long long>, vector<int>> dijkstra(int start) {
    using Stare = pair<long long, int>;
    vector<long long> d(n + 1, INF);
    vector<int> tata(n + 1, 0);
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    d[start] = 0;
    Q.push({0, start});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (du > d[u]) continue;
        for (auto [v, c] : G[u]) {
            if (du + c < d[v]) {
                d[v] = du + c;
                tata[v] = u;
                Q.push({d[v], v});
            }
        }
    }
    return {d, tata};
}

int main() {
    ifstream fin("trilant.in");
    ofstream fout("trilant.out");

    int m, capat[3];
    fin >> n >> m >> capat[0] >> capat[1] >> capat[2];
    G.resize(n + 1);
    for (int x, y, c; m--;) {
        fin >> x >> y >> c;
        G[x].push_back({y, c});
        G[y].push_back({x, c});
    }

    vector<long long> suma(n + 1, 0);
    vector<int> tata[3];
    for (int i = 0; i < 3; ++i) {
        auto [d, t] = dijkstra(capat[i]);
        for (int x = 1; x <= n; ++x) suma[x] += d[x];
        tata[i] = t;
    }
    int x = min_element(suma.begin() + 1, suma.end()) - suma.begin();

    fout << suma[x] << '\n';
    for (auto &t : tata) {
        vector<int> drum;
        for (int v = x; v; v = t[v]) drum.push_back(v);   // de la x înapoi spre capăt
        fout << drum.size();
        for (int v : drum) fout << ' ' << v;
        fout << '\n';
    }
}
// #endregion
