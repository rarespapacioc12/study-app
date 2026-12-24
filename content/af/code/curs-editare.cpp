// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Distanța Levenshtein: matricea c, distanța și un șir minim de operații (s1 -> s2).
int main() {
    string s1, s2;
    getline(cin, s1);
    getline(cin, s2);
    int n = s1.size(), m = s2.size();
    vector<vector<int>> c(n + 1, vector<int>(m + 1));
    for (int i = 0; i <= n; ++i)
        for (int j = 0; j <= m; ++j)
            if (i == 0) c[i][j] = j;
            else if (j == 0) c[i][j] = i;
            else if (s1[i - 1] == s2[j - 1]) c[i][j] = c[i - 1][j - 1];
            else c[i][j] = 1 + min({c[i - 1][j], c[i][j - 1], c[i - 1][j - 1]});

    for (auto &linie : c) {
        for (int x : linie) cout << x << ' ';
        cout << '\n';
    }
    cout << "distanta: " << c[n][m] << '\n';

    vector<string> op;                         // de la ultima operație spre prima
    for (int i = n, j = m; i > 0 || j > 0;) {
        if (i > 0 && j > 0 && s1[i - 1] == s2[j - 1]) {
            op.push_back(string("pastram ") + s1[i - 1]);
            --i, --j;
        } else if (j > 0 && c[i][j] == 1 + c[i][j - 1]) {
            op.push_back(string("inseram ") + s2[j - 1]);
            --j;
        } else if (i > 0 && j > 0 && c[i][j] == 1 + c[i - 1][j - 1]) {
            op.push_back(string("modificam ") + s1[i - 1] + " in " + s2[j - 1]);
            --i, --j;
        } else {
            op.push_back(string("stergem ") + s1[i - 1]);
            --i;
        }
    }
    reverse(op.begin(), op.end());
    for (auto &x : op) cout << x << '\n';
}
// #endregion
