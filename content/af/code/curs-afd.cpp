// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Simulează un automat finit determinist. Intrare: alfabetul (un șir), numărul de stări,
// tabelul de tranziții, numărul de stări finale și stările finale, apoi cuvintele.
int main() {
    string alfabet;
    int stari, finale;
    cin >> alfabet >> stari;
    vector<vector<int>> d(stari, vector<int>(alfabet.size()));
    for (auto &linie : d)
        for (int &x : linie) cin >> x;
    cin >> finale;
    vector<bool> finala(stari);
    for (int q; finale--;) cin >> q, finala[q] = true;

    for (string S; cin >> S;) {
        int q = 0;                             // starea inițială
        for (char c : S) q = d[q][alfabet.find(c)];
        cout << S << ": stare " << q << (finala[q] ? ", acceptat\n" : ", respins\n");
    }
}
// #endregion
