// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Paduri {   // mulțimi disjuncte: reuniune ponderată + compresie de cale
    vector<int> tata, h;
    Paduri(int n) : tata(n + 1), h(n + 1, 0) { iota(tata.begin(), tata.end(), 0); }
    int reprez(int u) { return tata[u] == u ? u : tata[u] = reprez(tata[u]); }
    bool reuneste(int u, int v) {   // false dacă erau deja în aceeași mulțime
        u = reprez(u), v = reprez(v);
        if (u == v) return false;
        if (h[u] < h[v]) swap(u, v);
        tata[v] = u;
        if (h[u] == h[v]) ++h[u];
        return true;
    }
};

int main() {
    int n, m;
    cin >> n >> m;
    vector<array<int, 3>> E(m);   // cost, u, v
    for (auto& [c, u, v] : E) cin >> u >> v >> c;
    stable_sort(E.begin(), E.end(), [](auto& a, auto& b) { return a[0] < b[0]; });

    Paduri p(n);
    int reprez = 0, reuneste = 0;
    for (auto [c, u, v] : E) {
        if (reuneste == n - 1) break;
        reprez += 2;                              // Reprez(u) != Reprez(v)
        if (p.reuneste(u, v)) ++reuneste;
    }
    cout << n << ' ' << reprez << ' ' << reuneste << '\n';
}
// #endregion
