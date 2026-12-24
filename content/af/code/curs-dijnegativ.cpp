// #region solutie
#include <bits/stdc++.h>
using namespace std;

const int INF = 1e9;

struct Arc { int x, y, c; };

// Dijkstra ca în curs: fiecare vârf este selectat o singură dată
vector<int> dijkstra(int n, const vector<Arc> &arce, int s) {
    vector<int> d(n + 1, INF), selectat(n + 1, 0);
    d[s] = 0;
    for (int pas = 1; pas <= n; ++pas) {
        int u = 0;
        for (int v = 1; v <= n; ++v)
            if (!selectat[v] && (u == 0 || d[v] < d[u])) u = v;
        if (d[u] == INF) break;
        selectat[u] = 1;
        for (auto [x, y, c] : arce)
            if (x == u && d[x] + c < d[y]) d[y] = d[x] + c;
    }
    return d;
}

// Bellman-Ford: n-1 etape, la fiecare se relaxează toate arcele
vector<int> bellmanFord(int n, const vector<Arc> &arce, int s) {
    vector<int> d(n + 1, INF);
    d[s] = 0;
    for (int i = 1; i <= n - 1; ++i)
        for (auto [x, y, c] : arce)
            if (d[x] != INF && d[x] + c < d[y]) d[y] = d[x] + c;
    return d;
}

// Intrare: n m s, apoi m arce (x y cost), fără circuite negative. Afișează d după Dijkstra și după Bellman-Ford.
int main() {
    int n, m, s;
    cin >> n >> m >> s;
    vector<Arc> arce(m);
    for (auto &[x, y, c] : arce) cin >> x >> y >> c;
    for (auto &d : {dijkstra(n, arce, s), bellmanFord(n, arce, s)}) {
        for (int v = 1; v <= n; ++v) cout << (d[v] == INF ? "inf" : to_string(d[v])) << ' ';
        cout << '\n';
    }
}
// #endregion
