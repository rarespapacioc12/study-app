// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("bfs.in");
    ofstream fout("bfs.out");

    int n, m, start;
    fin >> n >> m >> start;
    vector<vector<int>> G(n + 1);
    for (int x, y; m--;) {
        fin >> x >> y;
        G[x].push_back(y);
    }

    vector<int> dist(n + 1, -1);   // -1 = nevizitat
    queue<int> q;
    dist[start] = 0;
    q.push(start);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : G[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
    }

    for (int i = 1; i <= n; ++i) fout << dist[i] << ' ';
}
// #endregion
