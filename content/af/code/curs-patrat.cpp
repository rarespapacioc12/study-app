// #region solutie
#include <bits/stdc++.h>
using namespace std;

using Graph = vector<vector<char>>;    // matrice de adiacență

int main() {
    int n, m;
    cin >> n >> m;
    Graph start(n, vector<char>(n, 0));
    for (int x, y; m--;) {
        cin >> x >> y;
        start[x - 1][y - 1] = start[y - 1][x - 1] = 1;
    }

    // BFS în „graful grafurilor”: un pas = o transformare t pe pătrat
    set<Graph> seen = {start};
    queue<Graph> q;
    q.push(start);
    while (!q.empty()) {
        Graph g = q.front();
        q.pop();
        for (int a = 0; a < n; ++a)
            for (int b = 0; b < n; ++b)
                for (int c = 0; c < n; ++c)
                    for (int e = 0; e < n; ++e) {
                        if (set<int>{a, b, c, e}.size() < 4) continue;
                        // ab, ce muchii; ac, be nu sunt muchii
                        if (!g[a][b] || !g[c][e] || g[a][c] || g[b][e]) continue;
                        Graph h = g;
                        h[a][b] = h[b][a] = h[c][e] = h[e][c] = 0;
                        h[a][c] = h[c][a] = h[b][e] = h[e][b] = 1;
                        if (seen.insert(h).second) q.push(h);
                    }
    }
    cout << seen.size() << '\n';
}
// #endregion
