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
    int p, q, m;                             // X = 1..p, Y = 1..q
    cin >> p >> q >> m;
    int s = 0, t = p + q + 1;
    Retea N(t + 1);
    for (int x = 1; x <= p; ++x) N.adauga(s, x, 1);
    vector<array<int, 3>> muchii(m);         // x, y, arcul din rețea
    for (auto& [x, y, arc] : muchii) {
        cin >> x >> y;
        arc = N.adauga(x, p + y, 1);
    }
    for (int y = 1; y <= q; ++y) N.adauga(p + y, t, 1);

    cout << N.fluxMaxim(s, t) << '\n';
    sort(muchii.begin(), muchii.end());
    for (auto [x, y, arc] : muchii)
        if (N.arce[arc].cap == 0) cout << x << ' ' << y << '\n';   // arc saturat = muchie din cuplaj
}
// #endregion
