// #region solutie
#include <bits/stdc++.h>
using namespace std;

void afiseaza(string nume, vector<int> s) {
    sort(s.begin(), s.end());
    cout << nume;
    for (int x : s) cout << ' ' << x;
    cout << '\n';
}

int main() {
    string tip;   // "orientat" sau "neorientat"
    int n, m;
    cin >> tip >> n >> m;
    vector<int> in(n), out(n), d(n);
    for (int u, v; m--;) {
        cin >> u >> v;
        ++out[u - 1];
        ++in[v - 1];
        ++d[u - 1];   // la o buclă, ambele adunări cad pe același vârf
        ++d[v - 1];
    }
    if (tip == "orientat") {
        for (int i = 0; i < n; ++i) cout << i + 1 << ' ' << in[i] << ' ' << out[i] << ' ' << d[i] << '\n';
        afiseaza("s-", in);
        afiseaza("s+", out);
    } else {
        for (int i = 0; i < n; ++i) cout << i + 1 << ' ' << d[i] << '\n';
        afiseaza("s", d);
    }
}
// #endregion
