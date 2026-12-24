// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Vectorul pi al tiparului și căutarea în O(n + m) doar cu el, fără automat.
int main() {
    string S, P;
    cin >> S >> P;
    int n = S.size(), m = P.size();
    vector<int> pi(m + 1);                     // pi[i] se referă la prefixul de lungime i
    for (int i = 2, q = 0; i <= m; ++i) {
        while (q > 0 && P[q] != P[i - 1]) q = pi[q];   // următorul prefix care este și sufix
        if (P[q] == P[i - 1]) ++q;
        pi[i] = q;
    }
    cout << "pi:";
    for (int i = 1; i <= m; ++i) cout << ' ' << pi[i];

    cout << "\npozitii:";
    for (int i = 0, q = 0; i < n; ++i) {
        while (q > 0 && (q == m || P[q] != S[i])) q = pi[q];
        if (P[q] == S[i]) ++q;
        if (q == m) cout << ' ' << i - m + 1;
    }
    cout << '\n';
}
// #endregion
