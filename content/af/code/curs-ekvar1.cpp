// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n, m, s, t;
vector<vector<int>> c, f;                  // matrice: capacitate și flux
vector<vector<int>> ies, intra;            // vecini pe arce directe, respectiv inverse
vector<int> tata, viz;

bool construieste_lant_nesat_BF() {
    tata.assign(n + 1, 0);
    viz.assign(n + 1, 0);
    queue<int> C;
    C.push(s);
    viz[s] = 1;
    while (!C.empty()) {
        int i = C.front();
        C.pop();
        for (int j : ies[i])               // arc direct ij
            if (!viz[j] && c[i][j] > f[i][j]) {
                C.push(j); viz[j] = 1; tata[j] = i;
                if (j == t) return true;
            }
        for (int j : intra[i])             // arc invers ji
            if (!viz[j] && f[j][i] > 0) {
                C.push(j); viz[j] = 1; tata[j] = -i;
                if (j == t) return true;
            }
    }
    return false;
}

void revizuieste_flux_lant() {
    int iP = INT_MAX;
    vector<int> lant = {t};
    for (int j = t; j != s; j = abs(tata[j])) {
        int i = abs(tata[j]);
        iP = min(iP, tata[j] > 0 ? c[i][j] - f[i][j] : f[j][i]);
        lant.push_back(i);
    }
    for (int j = t; j != s; j = abs(tata[j])) {
        int i = abs(tata[j]);
        if (tata[j] > 0) f[i][j] += iP;    // arc direct
        else f[j][i] -= iP;                // arc invers
    }
    cout << iP << ':';
    for (int k = lant.size() - 1; k >= 0; --k) cout << ' ' << lant[k];
    cout << '\n';
}

int main() {
    cin >> n >> m >> s >> t;
    c.assign(n + 1, vector<int>(n + 1));
    f = c;
    ies.resize(n + 1);
    intra.resize(n + 1);
    vector<pair<int, int>> arce;
    for (int i = 0, x, y, cap; i < m; ++i) {
        cin >> x >> y >> cap;
        c[x][y] = cap;
        ies[x].push_back(y);
        intra[y].push_back(x);
        arce.push_back({x, y});
    }
    for (int v = 1; v <= n; ++v) {
        sort(ies[v].begin(), ies[v].end());
        sort(intra[v].begin(), intra[v].end());
    }

    while (construieste_lant_nesat_BF()) revizuieste_flux_lant();

    long long val = 0;
    for (int y : ies[s]) val += f[s][y];
    for (int x : intra[s]) val -= f[x][s];
    cout << "flux " << val << '\n';
    for (auto [x, y] : arce) cout << x << ' ' << y << ' ' << f[x][y] << '\n';
    cout << "taietura";
    for (int v = 1; v <= n; ++v) if (viz[v]) cout << ' ' << v;
    cout << '\n';
}
// #endregion
