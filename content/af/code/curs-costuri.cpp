// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Distanța de editare cu costuri diferite pentru inserare, ștergere și modificare.
int main() {
    int ins, ster, modif;
    string s1, s2;
    cin >> ins >> ster >> modif;
    cin.ignore();                              // sfârșitul primei linii
    getline(cin, s1);
    getline(cin, s2);
    int n = s1.size(), m = s2.size();
    vector<vector<int>> c(n + 1, vector<int>(m + 1));
    for (int i = 0; i <= n; ++i)
        for (int j = 0; j <= m; ++j) {
            if (i == 0) { c[i][j] = j * ins; continue; }
            if (j == 0) { c[i][j] = i * ster; continue; }
            int pas = s1[i - 1] == s2[j - 1] ? 0 : modif;
            c[i][j] = min({c[i - 1][j] + ster, c[i][j - 1] + ins, c[i - 1][j - 1] + pas});
        }
    cout << c[n][m] << '\n';
}
// #endregion
