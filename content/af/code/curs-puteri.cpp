// #region solutie
#include <bits/stdc++.h>
using namespace std;

using Matrice = vector<vector<long long>>;

Matrice inmulteste(const Matrice &a, const Matrice &b) {
    int n = a.size();
    Matrice c(n, vector<long long>(n));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            for (int t = 0; t < n; ++t) c[i][j] += a[i][t] * b[t][j];   // t = penultimul vârf
    return c;
}

int main() {
    int n, m, k;
    cin >> n >> m >> k;                  // k >= 1
    Matrice A(n, vector<long long>(n));
    for (int u, v; m--;) {
        cin >> u >> v;
        A[u - 1][v - 1] = 1;
    }

    Matrice P = A;
    for (int i = 2; i <= k; ++i) P = inmulteste(P, A);
    for (auto &linie : P) {
        for (long long x : linie) cout << x << ' ';
        cout << '\n';
    }
}
// #endregion
