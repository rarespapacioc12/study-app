// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, q;
    cin >> n >> m >> q;
    set<pair<int, int>> E;
    for (int u, v; m--;) {
        cin >> u >> v;
        E.insert({u, v});
    }
    while (q--) {   // o secvență: k, apoi cele k vârfuri
        int k;
        cin >> k;
        vector<int> P(k);
        for (int& x : P) cin >> x;

        bool drum = true;
        set<pair<int, int>> arce;
        for (int i = 0; i + 1 < k; ++i) {
            drum = drum && E.count({P[i], P[i + 1]});
            arce.insert({P[i], P[i + 1]});
        }
        size_t varfuri = set<int>(P.begin(), P.end()).size();
        bool simplu = arce.size() == size_t(k - 1), elementar = varfuri == size_t(k);

        if (!drum) cout << "nu este drum\n";
        else cout << (elementar ? "elementar" : simplu ? "simplu" : "drum") << ' ' << k - 1 << '\n';
    }
}
// #endregion
