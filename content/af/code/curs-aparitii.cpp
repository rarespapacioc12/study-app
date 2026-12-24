// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Toate aparițiile lui P în S (se pot suprapune) și un număr maxim de apariții disjuncte.
int main() {
    string S, P;
    cin >> S >> P;
    int m = P.size();
    vector<int> pi(m + 1);
    for (int i = 2, q = 0; i <= m; ++i) {
        while (q > 0 && P[q] != P[i - 1]) q = pi[q];
        if (P[q] == P[i - 1]) ++q;
        pi[i] = q;
    }
    vector<int> toate, disjuncte;
    for (int i = 0, q = 0; i < (int)S.size(); ++i) {
        while (q > 0 && (q == m || P[q] != S[i])) q = pi[q];
        if (P[q] == S[i]) ++q;
        if (q == m) {
            int poz = i - m + 1;
            toate.push_back(poz);
            // alegem apariția care se termină prima dintre cele care nu ating ultima aleasă
            if (disjuncte.empty() || poz >= disjuncte.back() + m) disjuncte.push_back(poz);
        }
    }
    cout << "toate: " << toate.size() << " |";
    for (int p : toate) cout << ' ' << p;
    cout << "\ndisjuncte: " << disjuncte.size() << " |";
    for (int p : disjuncte) cout << ' ' << p;
    cout << '\n';
}
// #endregion
