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
    int n, k;
    cin >> n >> k;
    vector<array<int, 3>> job(n);          // [a, b), profit
    vector<int> timp;
    for (auto& [x, y, p] : job) { cin >> x >> y >> p; timp.push_back(x); timp.push_back(y); }
    sort(timp.begin(), timp.end());
    timp.erase(unique(timp.begin(), timp.end()), timp.end());
    auto poz = [&](int x) { return int(lower_bound(timp.begin(), timp.end(), x) - timp.begin()); };
    FluxCost N(timp.size());
    for (auto [x, y, p] : job) N.arc(poz(x), poz(y), 1, -p);
    for (size_t i = 1; i < timp.size(); ++i) N.arc(i - 1, i, k, 0);   // timp liber
    cout << -N.ruleaza(0, timp.size() - 1, k).second << '\n';
    for (int i = 0; i < n; ++i) if (N.folosit(i)) cout << i + 1 << ' ';
    cout << '\n';
}
// #endregion
