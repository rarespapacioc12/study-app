// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> vecini;
vector<int> pereche;                         // pereche[y] = linia cuplată cu coloana y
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
    int n;
    cin >> n;
    vector<vector<int>> M(n, vector<int>(n));
    for (auto& linie : M)
        for (int& x : linie) cin >> x;

    int p = accumulate(M[0].begin(), M[0].end(), 0);
    cout << p << '\n';
    while (p--) {
        vecini.assign(n, {});
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (M[i][j]) vecini[i].push_back(j);
        pereche.assign(n, -1);
        for (int i = 0; i < n; ++i) {
            vizitat.assign(n, false);
            cupleaza(i);                     // reușește mereu: graful rămas este regulat
        }
        vector<int> coloana(n);
        for (int j = 0; j < n; ++j) {
            coloana[pereche[j]] = j;
            M[pereche[j]][j] = 0;            // scădem matricea de permutări găsită
        }
        for (int j : coloana) cout << j + 1 << ' ';
        cout << '\n';
    }
}
// #endregion
