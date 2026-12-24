// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    ifstream fin("bellmanford.in");
    ofstream fout("bellmanford.out");

    int n, m;
    fin >> n >> m;
    vector<vector<pair<int, int>>> G(n + 1);
    for (int x, y, c; m--;) {
        fin >> x >> y >> c;
        G[x].push_back({y, c});
    }

    vector<long long> d(n + 1, INF);
    vector<int> intrari(n + 1);        // de câte ori a intrat vârful în coadă
    vector<bool> inCoada(n + 1);
    queue<int> q;                      // vârfurile cu eticheta modificată
    d[1] = 0;
    intrari[1] = 1;
    inCoada[1] = true;
    q.push(1);

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        inCoada[u] = false;

        for (auto [v, c] : G[u]) {
            if (d[u] + c < d[v]) {
                d[v] = d[u] + c;
                if (!inCoada[v]) {
                    if (++intrari[v] > n) {   // imposibil fără circuit negativ
                        fout << "Ciclu negativ!";
                        return 0;
                    }
                    inCoada[v] = true;
                    q.push(v);
                }
            }
        }
    }

    for (int i = 2; i <= n; ++i) fout << (d[i] == INF ? -1 : d[i]) << ' ';
}
// #endregion
