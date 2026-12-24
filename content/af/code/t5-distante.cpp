// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    ifstream fin("distante.in");
    ofstream fout("distante.out");

    int teste;
    fin >> teste;
    while (teste--) {
        int n, m, start;
        fin >> n >> m >> start;
        vector<long long> propus(n + 1, INF), d(n + 1, INF);   // poziția 0 rămâne INF în amândoi
        for (int i = 1; i <= n; ++i) fin >> propus[i];
        vector<vector<pair<int, int>>> G(n + 1);
        for (int x, y, c; m--;) {
            fin >> x >> y >> c;
            G[x].push_back({y, c});
            G[y].push_back({x, c});
        }

        using Stare = pair<long long, int>;
        priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
        d[start] = 0;
        Q.push({0, start});
        while (!Q.empty()) {
            auto [du, u] = Q.top();
            Q.pop();
            if (du > d[u]) continue;   // intrare veche
            for (auto [v, c] : G[u]) {
                if (du + c < d[v]) {
                    d[v] = du + c;
                    Q.push({d[v], v});
                }
            }
        }

        fout << (d == propus ? "DA\n" : "NU\n");
    }
}
// #endregion
