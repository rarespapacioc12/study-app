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
    ifstream fin("disjoint.in");
    ofstream fout("disjoint.out");

    int n, m;
    fin >> n >> m;
    Paduri p(n);
    for (int tip, x, y; m--;) {
        fin >> tip >> x >> y;
        if (tip == 1) p.reuneste(x, y);
        else fout << (p.reprez(x) == p.reprez(y) ? "DA\n" : "NU\n");
    }
}
// #endregion
