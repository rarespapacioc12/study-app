// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("loopover.in");
    ofstream fout("loopover.out");

    int cerinta, n;
    fin >> cerinta >> n;
    if (cerinta != 1) return 0;   // cerința 2 nu este tratată

    vector<vector<int>> a(n, vector<int>(n));
    for (auto& linie : a)
        for (int& x : linie) fin >> x;

    // s-au rotit doar linii dacă fiecare valoare este încă pe linia ei
    bool linii = true;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            if ((a[i][j] - 1) / n != i) linii = false;

    int total = 0;
    for (int k = 0; k < n; ++k) {
        int prima = linii ? k * n + 1 : k + 1;   // valoarea de la începutul liniei / coloanei k
        for (int p = 0; p < n; ++p) {
            int x = linii ? a[k][p] : a[p][k];
            if (x == prima) total += min(p, n - p);
        }
    }
    fout << total;
}
// #endregion
