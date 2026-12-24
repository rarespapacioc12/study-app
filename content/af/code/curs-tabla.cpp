// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> vecini;
vector<int> pereche;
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
    int m, n, k;                             // linii, coloane, pătrățele eliminate
    cin >> m >> n >> k;
    vector<vector<char>> lipsa(m, vector<char>(n));
    for (int l, c; k--;) { cin >> l >> c; lipsa[l - 1][c - 1] = true; }

    vecini.assign(m * n, {});
    pereche.assign(m * n, -1);
    int albe = 0, negre = 0, cuplate = 0;    // cele două culori ale tablei = cele două clase
    for (int l = 0; l < m; ++l)
        for (int c = 0; c < n; ++c) {
            if (lipsa[l][c]) continue;
            if ((l + c) % 2) { ++negre; continue; }
            ++albe;
            const int dl[] = {-1, 0, 0, 1}, dc[] = {0, -1, 1, 0};
            for (int d = 0; d < 4; ++d) {
                int a = l + dl[d], b = c + dc[d];
                if (a >= 0 && a < m && b >= 0 && b < n && !lipsa[a][b]) vecini[l * n + c].push_back(a * n + b);
            }
        }
    for (int x = 0; x < m * n; ++x) {
        vizitat.assign(m * n, false);
        cuplate += cupleaza(x);
    }

    if (cuplate != albe || albe != negre) {
        cout << "NU\n";
        return 0;
    }
    cout << "DA\n";
    for (int y = 0; y < m * n; ++y)
        if (pereche[y] != -1)
            cout << pereche[y] / n + 1 << ' ' << pereche[y] % n + 1 << ' ' << y / n + 1 << ' ' << y % n + 1 << '\n';
}
// #endregion
