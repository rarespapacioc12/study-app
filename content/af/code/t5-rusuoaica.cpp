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
    ifstream fin("rusuoaica.in");
    ofstream fout("rusuoaica.out");

    int n, m;
    long long a;
    fin >> n >> m >> a;
    vector<array<long long, 3>> E;   // cost, x, y
    long long total = 0;
    for (long long x, y, c; m--;) {
        fin >> x >> y >> c;
        total -= c;                        // presupunem că vindem toate drumurile
        if (c <= a) E.push_back({c, x, y});
    }
    sort(E.begin(), E.end());

    Paduri p(n);
    int componente = n;
    for (const auto& [c, x, y] : E)
        if (p.reuneste(x, y)) {
            total += 2 * c;                // îl păstrăm: pierdem câștigul c și plătim c
            --componente;
        }
    total += (componente - 1) * a;         // drumuri noi între componente
    fout << total;
}
// #endregion
