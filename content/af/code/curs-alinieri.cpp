// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Toate alinierile optime dintre s1 și s2: mergem înapoi din (n, m) pe toate celulele
// care dau egalitate în recurență. „-” sus = inserare, „-” jos = ștergere.
string s1, s2;
vector<vector<int>> c;
int cate = 0;

void inapoi(int i, int j, string sus, string jos) {
    if (i == 0 && j == 0) {
        ++cate;
        reverse(sus.begin(), sus.end());
        reverse(jos.begin(), jos.end());
        cout << sus << '\n' << jos << "\n\n";
        return;
    }
    if (j > 0 && c[i][j] == c[i][j - 1] + 1) inapoi(i, j - 1, sus + '-', jos + s2[j - 1]);
    if (i > 0 && j > 0 && c[i][j] == c[i - 1][j - 1] + (s1[i - 1] != s2[j - 1]))
        inapoi(i - 1, j - 1, sus + s1[i - 1], jos + s2[j - 1]);
    if (i > 0 && c[i][j] == c[i - 1][j] + 1) inapoi(i - 1, j, sus + s1[i - 1], jos + '-');
}

int main() {
    getline(cin, s1);
    getline(cin, s2);
    int n = s1.size(), m = s2.size();
    c.assign(n + 1, vector<int>(m + 1));
    for (int i = 0; i <= n; ++i)
        for (int j = 0; j <= m; ++j)
            if (i == 0) c[i][j] = j;
            else if (j == 0) c[i][j] = i;
            else if (s1[i - 1] == s2[j - 1]) c[i][j] = c[i - 1][j - 1];
            else c[i][j] = 1 + min({c[i - 1][j], c[i][j - 1], c[i - 1][j - 1]});
    inapoi(n, m, "", "");
    cout << "alinieri: " << cate << '\n';
}
// #endregion
