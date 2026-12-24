// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, p;                                // lungimea cuvintelor, numărul de cifre din alfabet
    cin >> n >> p;
    int V = 1;                               // vârfurile lui B(n-1) = numerele de n - 1 cifre în baza p
    for (int i = 1; i < n; ++i) V *= p;

    vector<int> urm(V);                      // următoarea cifră nefolosită din fiecare vârf
    vector<pair<int, int>> stiva = {{0, -1}};   // vârf, eticheta arcului prin care s-a ajuns
    string cifre;
    while (!stiva.empty()) {
        auto [v, arc] = stiva.back();
        if (urm[v] < p) {
            int eticheta = v * p + urm[v]++;
            stiva.push_back({eticheta % V, eticheta});   // se pierde prima cifră
        } else {
            if (arc != -1) cifre += char('0' + arc / V); // prima cifră a etichetei
            stiva.pop_back();
        }
    }
    reverse(cifre.begin(), cifre.end());
    cout << cifre << '\n';
}
// #endregion
