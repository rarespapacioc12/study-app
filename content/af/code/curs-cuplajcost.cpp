// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct FluxCost {
    struct Arc { int x, y; long long cf, cost; };
    vector<Arc> a;                         // arcul i și inversul lui, i ^ 1
    int n;
    FluxCost(int n) : n(n) {}
    void arc(int x, int y, long long cap, long long cost) {
        a.push_back({x, y, cap, cost});
        a.push_back({y, x, 0, -cost});     // anularea unei unități recuperează costul
    }
    long long folosit(int i) { return a[2 * i + 1].cf; }   // fluxul pe al i-lea arc adăugat
    // Drumuri minime succesive cu Bellman-Ford; cel mult `limita` unități. Întoarce (flux, cost).
    pair<long long, long long> ruleaza(int s, int t, long long limita = LLONG_MAX) {
        const long long INF = LLONG_MAX / 4;
        long long F = 0, C = 0;
        while (F < limita) {
            vector<long long> d(n, INF);
            vector<int> din(n, -1);
            d[s] = 0;
            for (bool schimbat = true; schimbat;) {
                schimbat = false;
                for (size_t i = 0; i < a.size(); ++i) {
                    auto& e = a[i];
                    if (e.cf > 0 && d[e.x] < INF && d[e.x] + e.cost < d[e.y]) {
                        d[e.y] = d[e.x] + e.cost;
                        din[e.y] = i;
                        schimbat = true;
                    }
                }
            }
            if (d[t] == INF) break;
            long long f = limita - F;
            for (int v = t; v != s; v = a[din[v]].x) f = min(f, a[din[v]].cf);
            for (int v = t; v != s; v = a[din[v]].x) { a[din[v]].cf -= f; a[din[v] ^ 1].cf += f; }
            F += f;
            C += f * d[t];
        }
        return {F, C};
    }
};

int main() {
    int p, q, m;                           // stânga 1..p, dreapta 1..q
    cin >> p >> q >> m;
    int s = 0, t = p + q + 1;
    FluxCost N(t + 1);
    vector<pair<int, int>> e(m);
    for (auto& [x, y] : e) {
        int c;
        cin >> x >> y >> c;
        N.arc(x, p + y, 1, c);
    }
    for (int i = 1; i <= p; ++i) N.arc(s, i, 1, 0);
    for (int j = 1; j <= q; ++j) N.arc(p + j, t, 1, 0);
    auto [F, C] = N.ruleaza(s, t);
    cout << F << ' ' << C << '\n';
    for (int i = 0; i < m; ++i) if (N.folosit(i)) cout << e[i].first << ' ' << e[i].second << '\n';
}
// #endregion
