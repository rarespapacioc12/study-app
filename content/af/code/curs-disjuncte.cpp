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
    int n, m, s, t, k, varfuri;            // varfuri = 1: disjuncte și pe vârfuri
    cin >> n >> m >> s >> t >> k >> varfuri;
    FluxCost N(2 * n + 1);                 // v = intrarea, v + n = ieșirea
    for (int v = 1; v <= n; ++v) N.arc(v, v + n, varfuri && v != s && v != t ? 1 : k, 0);
    for (int x, y, c; m--;) { cin >> x >> y >> c; N.arc(x + n, y, 1, c); }
    auto [F, C] = N.ruleaza(s, t + n, k);
    if (F < k) cout << "imposibil\n";
    else cout << C << '\n';
}
// #endregion
