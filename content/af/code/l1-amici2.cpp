// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("amici2.in");
    ofstream fout("amici2.out");

    int teste;
    fin >> teste;
    while (teste--) {
        int n, m;
        fin >> n >> m;
        vector<vector<int>> G(n + 1);
        for (int x, y; m--;) {
            fin >> x >> y;
            G[x].push_back(y);
            G[y].push_back(x);
        }

        vector<int> dist(n + 1, -1);
        queue<int> q;
        dist[1] = 0;
        q.push(1);
        int departe = 0;   // cea mai mare distanță găsită
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            departe = dist[u];   // BFS scoate vârfurile în ordinea distanței
            for (int v : G[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    q.push(v);
                }
            }
        }

        int k = 0;
        while ((1 << k) - 1 < departe) ++k;
        fout << k << '\n';
    }
}
// #endregion
