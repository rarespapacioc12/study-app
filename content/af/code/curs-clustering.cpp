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

int editare(const string& a, const string& b) {
    vector<int> d(b.size() + 1);
    iota(d.begin(), d.end(), 0);
    for (size_t i = 1; i <= a.size(); ++i) {
        int diag = d[0];
        d[0] = i;
        for (size_t j = 1; j <= b.size(); ++j) {
            int nou = min({d[j] + 1, d[j - 1] + 1, diag + (a[i - 1] != b[j - 1])});
            diag = exchange(d[j], nou);
        }
    }
    return d[b.size()];
}

int main() {
    int n, k;   // 2 <= k <= n
    cin >> n >> k;
    vector<string> s(n);
    for (auto& x : s) cin >> x;

    vector<array<int, 3>> E;   // graful complet: distanță, i, j
    for (int i = 0; i < n; ++i)
        for (int j = i + 1; j < n; ++j) E.push_back({editare(s[i], s[j]), i, j});
    sort(E.begin(), E.end());

    Paduri p(n);
    int clase = n, separare = -1;
    for (auto [d, i, j] : E) {
        if (p.reprez(i) == p.reprez(j)) continue;
        if (clase == k) {          // prima muchie dintre clase diferite dă gradul de separare
            separare = d;
            break;
        }
        p.reuneste(i, j);
        --clase;
    }

    cout << separare << '\n';
    for (int i = 0; i < n; ++i) {
        vector<string> clasa;
        bool primul = true;
        for (int j = 0; j < n; ++j)
            if (p.reprez(j) == p.reprez(i)) {
                if (j < i) primul = false;
                clasa.push_back(s[j]);
            }
        if (!primul) continue;     // clasa a fost deja afișată
        for (auto& x : clasa) cout << x << ' ';
        cout << '\n';
    }
}
// #endregion
