// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, k;
    cin >> n >> m;
    vector<array<int, 4>> arce(m);                 // x, y, c, f
    map<pair<int, int>, int> id;
    for (int i = 0; i < m; ++i) {
        auto& [x, y, c, f] = arce[i];
        cin >> x >> y >> c >> f;
        id[{x, y}] = i;
    }
    cin >> k;
    vector<int> P(k);
    for (int& v : P) cin >> v;

    int iP = INT_MAX;
    vector<pair<int, int>> pasi;                   // (arcul, +1 direct / -1 invers)
    for (int i = 1; i < k; ++i) {
        bool direct = id.count({P[i - 1], P[i]});
        int e = direct ? id[{P[i - 1], P[i]}] : id.at({P[i], P[i - 1]});
        int rez = direct ? arce[e][2] - arce[e][3] : arce[e][3];
        cout << rez << ' ';
        iP = min(iP, rez);
        pasi.push_back({e, direct ? 1 : -1});
    }
    cout << "\ni(P) = " << iP << '\n';
    for (auto [e, semn] : pasi) arce[e][3] += semn * iP;
    for (auto [x, y, c, f] : arce) cout << x << ' ' << y << ' ' << f << '/' << c << '\n';
}
// #endregion
