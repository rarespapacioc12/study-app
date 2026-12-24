// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Ciclu hamiltonian de cost minim într-un graf orientat cu vârfurile 0..n-1 (n <= 18).
// C[j][k] = costul minim al unui drum care pleacă din 0, trece exact o dată prin vârfurile
// din mulțimea j (biții egali cu 1) și se termină în k.
int main() {
    int n, m;
    cin >> n >> m;
    const int INF = 1e9;
    vector<vector<int>> c(n, vector<int>(n, INF));
    vector<vector<int>> intra(n);              // intra[k] = vârfurile din care există arc spre k
    for (int x, y, w; m--;) {
        cin >> x >> y >> w;
        if (c[x][y] == INF) intra[y].push_back(x);
        c[x][y] = min(c[x][y], w);
    }
    vector<vector<int>> C(1 << n, vector<int>(n, INF)), tata(1 << n, vector<int>(n, -1));
    C[1][0] = 0;
    for (int j = 1; j < (1 << n); ++j)
        for (int k = 1; k < n; ++k)
            if ((j & 1) && (j >> k & 1))
                for (int i : intra[k]) {
                    if (!(j >> i & 1)) continue;
                    int inainte = C[j ^ (1 << k)][i];
                    if (inainte < INF && inainte + c[i][k] < C[j][k]) {
                        C[j][k] = inainte + c[i][k];
                        tata[j][k] = i;
                    }
                }

    int toate = (1 << n) - 1, best = INF, ultim = -1;
    for (int k : intra[0])
        if (k != 0 && C[toate][k] < INF && C[toate][k] + c[k][0] < best) {
            best = C[toate][k] + c[k][0];
            ultim = k;
        }
    if (ultim == -1) {
        cout << "Nu exista solutie\n";
        return 0;
    }
    vector<int> ciclu = {0};
    for (int j = toate, k = ultim; k != -1;) {
        ciclu.push_back(k);
        int i = tata[j][k];
        j ^= 1 << k;
        k = i;
    }
    reverse(ciclu.begin(), ciclu.end());
    cout << best << '\n';
    for (int v : ciclu) cout << v << ' ';
    cout << '\n';
}
// #endregion
