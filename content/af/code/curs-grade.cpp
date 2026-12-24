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
    int n;
    cin >> n;
    vector<int> iesire(n + 1), intrare(n + 1);
    for (int i = 1; i <= n; ++i) cin >> iesire[i];
    for (int i = 1; i <= n; ++i) cin >> intrare[i];
    long long total = accumulate(iesire.begin(), iesire.end(), 0LL);

    int s = 0, t = 2 * n + 1;                // x_i = i, y_j = n + j
    Retea N(t + 1);
    vector<array<int, 3>> arce;
    for (int i = 1; i <= n; ++i) {
        N.adauga(s, i, iesire[i]);
        N.adauga(n + i, t, intrare[i]);
        for (int j = 1; j <= n; ++j)
            if (i != j) arce.push_back({i, j, N.adauga(i, n + j, 1)});
    }

    if (total != accumulate(intrare.begin(), intrare.end(), 0LL) || N.fluxMaxim(s, t) != total) {
        cout << "NU\n";
        return 0;
    }
    cout << total << '\n';
    for (auto [i, j, arc] : arce)
        if (N.arce[arc].cap == 0) cout << i << ' ' << j << '\n';
}
// #endregion
