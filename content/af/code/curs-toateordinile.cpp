// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Ciclu hamiltonian de cost minim încercând toate permutările: O(n! * n), pentru n <= 10.
int main() {
    int n, m;
    cin >> n >> m;
    const long long INF = 1e18;
    vector<vector<long long>> c(n, vector<long long>(n, INF));
    for (long long x, y, w; m--;) {
        cin >> x >> y >> w;
        c[x][y] = min(c[x][y], w);
    }
    vector<int> p(n);
    iota(p.begin(), p.end(), 0);
    long long best = INF;
    do {
        long long s = 0;
        for (int i = 0; i < n && s < INF; ++i) {
            long long w = c[p[i]][p[(i + 1) % n]];
            s = w == INF ? INF : s + w;
        }
        best = min(best, s);
    } while (next_permutation(p.begin(), p.end()));
    if (n < 2 || best == INF) cout << "Nu exista solutie\n";
    else cout << best << '\n';
}
// #endregion
