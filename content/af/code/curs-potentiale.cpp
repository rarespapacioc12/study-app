// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Arc { int y; long long cf, cost; };

int main() {
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    vector<Arc> a;                         // arcul i și inversul lui, i ^ 1
    vector<vector<int>> G(n + 1);
    for (int x, y, cap, cost; m--;) {
        cin >> x >> y >> cap >> cost;
        G[x].push_back(a.size()); a.push_back({y, cap, cost});
        G[y].push_back(a.size()); a.push_back({x, 0, -cost});
    }

    // Potențiale inițiale: Bellman-Ford dintr-o sursă auxiliară, adică p = 0 peste tot la început.
    // Dacă toate costurile sunt >= 0, rămân 0 (cazul I).
    vector<long long> p(n + 1, 0);
    for (bool schimbat = true; schimbat;) {
        schimbat = false;
        for (int x = 1; x <= n; ++x)
            for (int i : G[x])
                if (a[i].cf > 0 && p[x] + a[i].cost < p[a[i].y]) {
                    p[a[i].y] = p[x] + a[i].cost;
                    schimbat = true;
                }
    }
    auto afiseaza = [&] {
        cout << "p:";
        for (int v = 1; v <= n; ++v) cout << ' ' << p[v];
        cout << '\n';
    };
    afiseaza();

    const long long INF = LLONG_MAX / 4;
    long long F = 0, C = 0;
    while (true) {
        vector<long long> d(n + 1, INF);
        vector<int> din(n + 1, -1);
        priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> q;
        d[s] = 0;
        q.push({0, s});
        while (!q.empty()) {
            auto [dx, x] = q.top();
            q.pop();
            if (dx != d[x]) continue;
            for (int i : G[x]) {
                auto [y, cf, cost] = a[i];
                long long redus = cost + p[x] - p[y];          // >= 0
                if (cf > 0 && dx + redus < d[y]) {
                    d[y] = dx + redus;
                    din[y] = i;
                    q.push({d[y], y});
                }
            }
        }
        if (d[t] == INF) break;

        long long maxd = 0;
        for (int v = 1; v <= n; ++v) if (d[v] < INF) maxd = max(maxd, d[v]);
        for (int v = 1; v <= n; ++v) p[v] += min(d[v], maxd);  // inaccesibile: cea mai mare distanță finită

        long long f = INF;
        vector<int> drum = {t};
        for (int v = t; v != s; v = a[din[v] ^ 1].y) {
            f = min(f, a[din[v]].cf);
            drum.push_back(a[din[v] ^ 1].y);
        }
        for (int v = t; v != s; v = a[din[v] ^ 1].y) { a[din[v]].cf -= f; a[din[v] ^ 1].cf += f; }
        long long cost = p[t] - p[s];                          // costul original al drumului
        F += f;
        C += f * cost;
        cout << f << " x " << cost << ':';
        for (int i = drum.size() - 1; i >= 0; --i) cout << ' ' << drum[i];
        cout << '\n';
        afiseaza();
    }
    cout << "F = " << F << ", C = " << C << '\n';
}
// #endregion
