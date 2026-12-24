// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> vecini;                  // vecini[i] = elementele submulțimii X_i
vector<int> pereche;                         // pereche[a] = submulțimea reprezentată de a
vector<char> vizitat;

// Caută un lanț de la x la un vârf liber din Y; merge pe orice muchie spre Y și înapoi doar pe muchii din cuplaj.
bool cupleaza(int x) {
    for (int y : vecini[x]) {
        if (vizitat[y]) continue;
        vizitat[y] = true;
        if (pereche[y] == -1 || cupleaza(pereche[y])) {
            pereche[y] = x;
            return true;
        }
    }
    return false;
}

int main() {
    int n, m;                                // A = {1, ..., n}, m submulțimi
    cin >> n >> m;
    vecini.assign(m + 1, {});
    pereche.assign(n + 1, -1);
    for (int i = 1, k; i <= m; ++i) {
        cin >> k;
        vecini[i].resize(k);
        for (int& a : vecini[i]) cin >> a;
    }

    for (int i = 1; i <= m; ++i) {
        vizitat.assign(n + 1, false);
        if (cupleaza(i)) continue;
        // S = X_i și submulțimile la care s-a ajuns; reuniunea lor are cu un element mai puțin decât |S|
        vector<int> S = {i};
        for (int a = 1; a <= n; ++a)
            if (vizitat[a]) S.push_back(pereche[a]);
        sort(S.begin(), S.end());
        cout << "NU\n";
        for (int j : S) cout << j << ' ';
        cout << '\n';
        return 0;
    }
    vector<int> r(m + 1);
    for (int a = 1; a <= n; ++a)
        if (pereche[a] != -1) r[pereche[a]] = a;
    cout << "DA\n";
    for (int i = 1; i <= m; ++i) cout << r[i] << ' ';
    cout << '\n';
}
// #endregion
