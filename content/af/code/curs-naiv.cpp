// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Căutarea naivă: afișează pozițiile (de la 0) pe care apare P în S și numărul de comparații.
int main() {
    string S, P;
    cin >> S >> P;
    int n = S.size(), m = P.size();
    long long comparatii = 0;
    cout << "pozitii:";
    for (int i = 0; i <= n - m; ++i) {         // ultima poziție posibilă este n - m
        int j = 0;
        while (j < m) {
            ++comparatii;
            if (S[i + j] != P[j]) break;
            ++j;
        }
        if (j == m) cout << ' ' << i;
    }
    cout << "\ncomparatii: " << comparatii << '\n';
}
// #endregion
