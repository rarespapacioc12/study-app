// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("rf.in");
    ofstream fout("rf.out");

    int n;
    fin >> n;
    vector<vector<int>> d(n + 1, vector<int>(n + 1)), nr = d;   // nr = numărul maxim de arce
    for (int i = 1; i <= n; ++i)
        for (int j = 1; j <= n; ++j) {
            fin >> d[i][j];
            nr[i][j] = (i != j);
        }

    for (int k = 1; k <= n; ++k)
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j <= n; ++j) {
                if (i == j || i == k || j == k) continue;
                int cost = d[i][k] + d[k][j], arce = nr[i][k] + nr[k][j];
                if (cost < d[i][j]) {
                    d[i][j] = cost;
                    nr[i][j] = arce;
                } else if (cost == d[i][j]) {
                    nr[i][j] = max(nr[i][j], arce);
                }
            }

    for (auto *a : {&d, &nr})
        for (int i = 1; i <= n; ++i) {
            for (int j = 1; j <= n; ++j) fout << (*a)[i][j] << ' ';
            fout << '\n';
        }
}
// #endregion
