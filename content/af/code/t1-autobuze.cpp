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
    ifstream fin("autobuze.in");
    ofstream fout("autobuze.out");

    int n;
    fin >> n;
    vector<int> v(n);
    for (int& x : v) fin >> x;
    sort(v.begin(), v.end());
    v.erase(unique(v.begin(), v.end()), v.end());   // valorile egale se divid

    int maxim = v.back();
    vector<bool> apare(maxim + 1, false);
    for (int x : v) apare[x] = true;

    int componente = v.size();
    Paduri p(v.size());
    for (size_t i = 0; i < v.size(); ++i)
        for (long long j = 2LL * v[i]; j <= maxim; j += v[i])   // multiplii lui v[i]
            if (apare[j]) {
                int k = lower_bound(v.begin(), v.end(), (int)j) - v.begin();
                componente -= p.reuneste(i, k);
            }

    fout << componente;
}
// #endregion
