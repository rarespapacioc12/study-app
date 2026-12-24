// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    ifstream fin("dijkstra.in");
    ofstream fout("dijkstra.out");

    int n, m;
    fin >> n >> m;
    vector<vector<pair<int, int>>> G(n + 1);   // G[x] = perechi (vecin, cost)
    for (int x, y, c; m--;) {
        fin >> x >> y >> c;
        G[x].push_back({y, c});
    }

    vector<long long> d(n + 1, INF);
    set<pair<long long, int>> Q;               // perechi (eticheta, vârf), ordonate după etichetă
    d[1] = 0;
    Q.insert({0, 1});
    while (!Q.empty()) {
        int u = Q.begin()->second;
        Q.erase(Q.begin());
        for (auto [v, c] : G[u]) {
            if (d[u] + c < d[v]) {
                Q.erase({d[v], v});            // „repara(Q, v)”: scoatem vechea etichetă
                d[v] = d[u] + c;
                Q.insert({d[v], v});
            }
        }
    }

    for (int i = 2; i <= n; ++i) fout << (d[i] == INF ? 0 : d[i]) << ' ';
}
// #endregion
