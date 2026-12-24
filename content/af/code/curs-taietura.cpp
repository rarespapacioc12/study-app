// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, k;
    cin >> n >> m;
    vector<array<int, 3>> arce(m);
    for (auto& [x, y, c] : arce) cin >> x >> y >> c;
    cin >> k;
    vector<bool> inX(n + 1);
    for (int v; k--;) { cin >> v; inX[v] = true; }

    long long cap = 0;
    string directe, inverse;
    for (auto [x, y, c] : arce) {
        string e = " " + to_string(x) + "-" + to_string(y);
        if (inX[x] && !inX[y]) { cap += c; directe += e; }
        if (!inX[x] && inX[y]) inverse += e;       // nu intră în capacitate
    }
    cout << "c(K) = " << cap << "\ndirecte:" << directe << "\ninverse:" << inverse << '\n';
}
// #endregion
