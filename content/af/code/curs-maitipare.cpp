// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Mai multe tipare într-un șir: pentru fiecare, câte apariții are. Timp O(k * n + lungimea tiparelor).
int main() {
    string S;
    int k;
    cin >> S >> k;
    for (string P; k-- && cin >> P;) {
        int m = P.size(), aparitii = 0;
        vector<int> pi(m + 1);
        for (int i = 2, q = 0; i <= m; ++i) {
            while (q > 0 && P[q] != P[i - 1]) q = pi[q];
            if (P[q] == P[i - 1]) ++q;
            pi[i] = q;
        }
        int q = 0;
        for (char c : S) {
            while (q > 0 && (q == m || P[q] != c)) q = pi[q];
            if (P[q] == c) ++q;
            if (q == m) ++aparitii;
        }
        cout << P << ": " << aparitii << '\n';
    }
}
// #endregion
