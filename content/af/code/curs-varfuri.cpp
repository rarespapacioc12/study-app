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
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    // vârful v devine arcul v -> n + v, de capacitate 1; s și t nu au limită
    Retea N(2 * n + 1);
    for (int v = 1; v <= n; ++v) N.adauga(v, n + v, v == s || v == t ? m : 1);
    vector<array<int, 3>> arce(m);
    for (auto& [u, v, arc] : arce) {
        cin >> u >> v;
        arc = N.adauga(n + u, v, 1);
    }

    int k = N.fluxMaxim(s, t);
    cout << k << '\n';
    vector<vector<int>> flux(n + 1);
    for (auto [u, v, arc] : arce)
        if (N.arce[arc].cap == 0) flux[u].push_back(v);

    // Fiecare unitate de flux pleacă din s și ajunge în t; buclele întâlnite se taie.
    for (int i = 0; i < k; ++i) {
        vector<int> drum = {s};
        while (drum.back() != t) {
            int v = flux[drum.back()].back();
            flux[drum.back()].pop_back();
            auto it = find(drum.begin(), drum.end(), v);
            drum.erase(it, drum.end());
            drum.push_back(v);
        }
        for (int v : drum) cout << v << ' ';
        cout << '\n';
    }
}
// #endregion
