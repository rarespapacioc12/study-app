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

struct Muchie { int x, y, c; };

int main() {
    ifstream fin("apm.in");
    ofstream fout("apm.out");

    int n, m;
    fin >> n >> m;
    vector<Muchie> E(m);
    for (auto& e : E) fin >> e.x >> e.y >> e.c;
    sort(E.begin(), E.end(), [](const Muchie& a, const Muchie& b) {
        return tie(a.c, a.x, a.y) < tie(b.c, b.x, b.y);
    });

    Paduri p(n);
    long long cost = 0;
    vector<Muchie> arbore;
    for (const auto& e : E) {
        if ((int)arbore.size() == n - 1) break;
        if (p.reuneste(e.x, e.y)) {
            cost += e.c;
            arbore.push_back(e);
        }
    }

    fout << cost << '\n' << arbore.size() << '\n';
    for (const auto& e : arbore) fout << e.x << ' ' << e.y << '\n';
}
// #endregion
