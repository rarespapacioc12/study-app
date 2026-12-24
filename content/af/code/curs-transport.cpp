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
    int d, q;                              // depozite, magazine
    cin >> d >> q;
    int s = 0, t = d + q + 1;
    FluxCost N(t + 1);
    vector<int> oferta(d), cerere(q);
    for (int& x : oferta) cin >> x;
    for (int& x : cerere) cin >> x;
    long long total = accumulate(cerere.begin(), cerere.end(), 0LL);
    for (int i = 0; i < d; ++i)
        for (int j = 0, c; j < q; ++j) { cin >> c; N.arc(1 + i, 1 + d + j, total, c); }
    for (int i = 0; i < d; ++i) N.arc(s, 1 + i, oferta[i], 0);
    for (int j = 0; j < q; ++j) N.arc(1 + d + j, t, cerere[j], 0);
    auto [F, C] = N.ruleaza(s, t);
    if (F < total) { cout << "imposibil\n"; return 0; }
    cout << C << '\n';
    for (int i = 0; i < d; ++i, cout << '\n')
        for (int j = 0; j < q; ++j) cout << N.folosit(i * q + j) << ' ';
}
// #endregion
