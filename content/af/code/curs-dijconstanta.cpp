// #region solutie
#include <bits/stdc++.h>
using namespace std;

const int INF = 1e9;

struct Arc { int x, y, c; };

// un drum minim s-t (Bellman-Ford); t este accesibil și nu există circuite de cost negativ sau zero
vector<int> drumMinim(int n, const vector<Arc> &arce, int s, int t) {
    vector<int> d(n + 1, INF), tata(n + 1, 0);
    d[s] = 0;
    for (int i = 1; i <= n - 1; ++i) {
        for (auto [x, y, c] : arce) {
            if (d[x] != INF && d[x] + c < d[y]) {
                d[y] = d[x] + c;
                tata[y] = x;
            }
        }
    }
    vector<int> drum;
    for (int v = t; v; v = tata[v]) drum.push_back(v);
    reverse(drum.begin(), drum.end());
    return drum;
}

// Intrare: n m s t K, apoi m arce. Afișează un drum minim s-t înainte și după ce adunăm K la fiecare cost.
int main() {
    int n, m, s, t, K;
    cin >> n >> m >> s >> t >> K;
    vector<Arc> arce(m);
    for (auto &[x, y, c] : arce) cin >> x >> y >> c;
    for (int v : drumMinim(n, arce, s, t)) cout << v << ' ';
    cout << '\n';
    for (auto &a : arce) a.c += K;
    for (int v : drumMinim(n, arce, s, t)) cout << v << ' ';
}
// #endregion
