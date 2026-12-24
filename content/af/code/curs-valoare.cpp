// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    vector<long long> iese(n + 1), intra(n + 1);
    bool ok = true;
    for (int x, y, c, f; m--;) {
        cin >> x >> y >> c >> f;
        if (f < 0 || f > c) ok = false;                       // mărginire
        iese[x] += f;
        intra[y] += f;
    }
    for (int v = 1; v <= n; ++v)
        if (v != s && v != t && intra[v] != iese[v]) ok = false;   // conservare
    if (ok) cout << "val(f) = " << iese[s] << '\n';
    else cout << "nu este flux\n";
}
// #endregion
