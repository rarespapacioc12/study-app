// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 1e18;

int main() {
    ifstream fin("pedrumuriminime.in");
    ofstream fout("pedrumuriminime.out");

    int n, m;
    fin >> n >> m;
    vector<vector<long long>> d(n + 1, vector<long long>(n + 1, INF));
    for (int i = 1; i <= n; ++i) d[i][i] = 0;
    for (long long x, y, c; m--;) {
        fin >> x >> y >> c;
        d[x][y] = d[y][x] = min(d[x][y], c);   // păstrăm cea mai ieftină muchie paralelă
    }

    for (int k = 1; k <= n; ++k)
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j <= n; ++j)
                d[i][j] = min(d[i][j], d[i][k] + d[k][j]);   // INF + INF încape în long long

    int q;
    fin >> q;
    for (int i, j, k; q--;) {
        fin >> i >> j >> k;
        fout << (d[i][j] < INF && d[i][k] + d[k][j] == d[i][j]);
    }
}
// #endregion
