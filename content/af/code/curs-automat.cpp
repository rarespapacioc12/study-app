// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Varianta 2: construiește automatul de potrivire în O(m * |alfabet|), apoi caută P în S în O(n).
// Alfabetul: literele A..Z. Se afișează tabelul (până la cea mai mare literă din P) și pozițiile.
int main() {
    string S, P;
    cin >> S >> P;
    int n = S.size(), m = P.size();
    vector<array<int, 26>> d(m + 1);
    d[0].fill(0);
    d[0][P[0] - 'A'] = 1;
    int q = 0;                                 // q = pi(P:i), starea după P[1..i-1]
    for (int i = 1; i <= m; ++i) {
        d[i] = d[q];                           // la nepotrivire ne purtăm ca din starea q
        if (i < m) {
            d[i][P[i] - 'A'] = i + 1;
            q = d[q][P[i] - 'A'];
        }
    }
    int litere = *max_element(P.begin(), P.end()) - 'A' + 1;
    for (int i = 0; i <= m; ++i) {
        for (int c = 0; c < litere; ++c) cout << d[i][c] << ' ';
        cout << '\n';
    }

    cout << "pozitii:";
    q = 0;
    for (int i = 0; i < n; ++i) {
        q = d[q][S[i] - 'A'];
        if (q == m) cout << ' ' << i - m + 1;
    }
    cout << '\n';
}
// #endregion
