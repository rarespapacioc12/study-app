// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> A, B;   // matricele de adiacență
vector<pair<int, int>> gA, gB;   // (grad interior, grad exterior)
vector<int> f;
vector<bool> folosit;

// Alege f(u), păstrând adiacența și neadiacența față de vârfurile deja asociate.
bool cauta(int u) {
    if (u == n) return true;
    for (int x = 0; x < n; ++x) {
        if (folosit[x] || gA[u] != gB[x]) continue;
        f[u] = x;
        bool bun = true;
        for (int v = 0; v <= u && bun; ++v)
            bun = A[u][v] == B[x][f[v]] && A[v][u] == B[f[v]][x];
        if (!bun) continue;
        folosit[x] = true;
        if (cauta(u + 1)) return true;
        folosit[x] = false;
    }
    return false;
}

int main() {
    string tip;   // "orientat" sau "neorientat"
    int m1, m2;
    cin >> tip >> n >> m1 >> m2;
    auto citeste = [&](int m, vector<vector<int>>& M, vector<pair<int, int>>& g) {
        M.assign(n, vector<int>(n));
        g.assign(n, {0, 0});
        for (int x, y; m--;) {
            cin >> x >> y;
            M[x - 1][y - 1] = 1;
            if (tip == "neorientat") M[y - 1][x - 1] = 1;
        }
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j) g[j].first += M[i][j], g[i].second += M[i][j];
    };
    citeste(m1, A, gA);
    citeste(m2, B, gB);
    f.resize(n);
    folosit.resize(n);

    if (m1 != m2 || !cauta(0)) {
        cout << "NU\n";
        return 0;
    }
    cout << "DA\n";
    for (int x : f) cout << x + 1 << ' ';
}
// #endregion
