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
    ifstream fin("retrotrees.in");
    ofstream fout("retrotrees.out");

    int n, m;
    fin >> n >> m;
    vector<array<long long, 3>> E(m);   // cost, x, y
    for (auto& [c, x, y] : E) fin >> x >> y >> c;
    sort(E.begin(), E.end());

    Paduri p(n);
    long long cost = 0;
    int componente = n;
    for (const auto& [c, x, y] : E) {
        if (componente <= 2) break;   // Kruskal fără ultima muchie
        if (p.reuneste(x, y)) {
            cost += c;
            --componente;
        }
    }
    fout << cost;
}
// #endregion
