// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("reinvent.in");
    ofstream fout("reinvent.out");

    const int INF = 1e9;
    int n, m, k;
    fin >> n >> m >> k;
    vector<vector<int>> G(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }

    vector<int> dist(n + 1, INF), sursa(n + 1);
    queue<int> q;
    for (int x; k--;) {
        fin >> x;
        dist[x] = 0;
        sursa[x] = x;
        q.push(x);
    }

    int best = INF;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : G[u]) {
            if (dist[v] == INF) {
                dist[v] = dist[u] + 1;
                sursa[v] = sursa[u];
                q.push(v);
            } else if (sursa[v] != sursa[u]) {   // muchie între două zone
                best = min(best, dist[u] + 1 + dist[v]);
            }
        }
    }
    fout << best;
}
// #endregion
