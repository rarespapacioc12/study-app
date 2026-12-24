// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("royfloyd.in");
    ofstream fout("royfloyd.out");

    int n;
    fin >> n;
    vector<vector<int>> d(n + 1, vector<int>(n + 1));
    for (int i = 1; i <= n; ++i)
        for (int j = 1; j <= n; ++j) fin >> d[i][j];   // 0 în afara diagonalei = nu există arc

    for (int k = 1; k <= n; ++k)
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j <= n; ++j) {
                if (i == j || !d[i][k] || !d[k][j]) continue;
                if (!d[i][j] || d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];
            }

    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) fout << d[i][j] << ' ';
        fout << '\n';
    }
}
// #endregion
