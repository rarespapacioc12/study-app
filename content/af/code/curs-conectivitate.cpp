// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Retea {
    struct Arc { int v; long long cap; };    // cap = capacitatea reziduală
    vector<Arc> arce;                        // inversul arcului e este e ^ 1
    vector<vector<int>> g;
    Retea(int n) : g(n) {}

    int adauga(int u, int v, long long c, long long inapoi = 0) {
        g[u].push_back(arce.size()); arce.push_back({v, c});
        g[v].push_back(arce.size()); arce.push_back({u, inapoi});
        return arce.size() - 2;
    }
    // BFS prin arce nesaturate: arcul prin care s-a ajuns în fiecare vârf (-1 = nevizitat)
    vector<int> bfs(int s) {
        vector<int> prin(g.size(), -1);
        prin[s] = -2;
        queue<int> q;
        q.push(s);
        while (!q.empty()) {
            int u = q.front(); q.pop();
            for (int e : g[u])
                if (arce[e].cap > 0 && prin[arce[e].v] == -1) {
                    prin[arce[e].v] = e;
                    q.push(arce[e].v);
                }
        }
        return prin;
    }
    long long fluxMaxim(int s, int t) {
        long long total = 0;
        while (true) {
            vector<int> prin = bfs(s);
            if (prin[t] == -1) return total;
            long long r = LLONG_MAX;
            for (int v = t; v != s; v = arce[prin[v] ^ 1].v) r = min(r, arce[prin[v]].cap);
            for (int v = t; v != s; v = arce[prin[v] ^ 1].v) {
                arce[prin[v]].cap -= r;
                arce[prin[v] ^ 1].cap += r;
            }
            total += r;
        }
    }
};

int main() {
    int n, m;                                // n >= 2
    cin >> n >> m;
    vector<pair<int, int>> muchii(m);
    for (auto& [u, v] : muchii) cin >> u >> v;

    // O tăietură desparte vârful 1 de cel puțin un vârf t, deci ajung n - 1 fluxuri.
    long long k = LLONG_MAX;
    for (int t = 2; t <= n; ++t) {
        Retea N(n + 1);
        for (auto [u, v] : muchii) N.adauga(u, v, 1, 1);
        k = min(k, N.fluxMaxim(1, t));
    }
    cout << k << '\n';
}
// #endregion
