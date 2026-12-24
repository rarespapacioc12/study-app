// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;                                // graf conex, m >= 1
    cin >> n >> m;
    vector<int> X(m), Y(m), grad(n + 1);
    for (int e = 0; e < m; ++e) {
        cin >> X[e] >> Y[e];
        ++grad[X[e]];
        ++grad[Y[e]];
    }
    // unim vârfurile de grad impar două câte două, cu muchii fictive (indici >= m)
    vector<int> impare;
    for (int v = 1; v <= n; ++v)
        if (grad[v] % 2) impare.push_back(v);
    for (int i = 0; i < impare.size(); i += 2) {
        X.push_back(impare[i]);
        Y.push_back(impare[i + 1]);
    }
    vector<vector<int>> inc(n + 1);
    for (int e = 0; e < X.size(); ++e) {
        inc[X[e]].push_back(e);
        inc[Y[e]].push_back(e);
    }

    // Hierholzer; reținem și muchia prin care s-a ajuns în vârf. Pornim cu o muchie fictivă, dacă există.
    vector<char> folosita(X.size());
    vector<pair<int, int>> stiva = {{X.back(), -1}}, ciclu;
    while (!stiva.empty()) {
        int v = stiva.back().first;
        while (!inc[v].empty() && folosita[inc[v].back()]) inc[v].pop_back();
        if (inc[v].empty()) {
            ciclu.push_back(stiva.back());
            stiva.pop_back();
        } else {
            int e = inc[v].back();
            folosita[e] = true;
            stiva.push_back({X[e] ^ Y[e] ^ v, e});
        }
    }

    cout << max<int>(1, impare.size() / 2) << '\n';
    // ciclul este citit invers, deci muchia lui ciclu[i] duce spre ciclu[i + 1]
    if (!impare.empty()) ciclu.pop_back();   // vârful de pornire, dinaintea primei muchii fictive
    for (auto [v, e] : ciclu) {
        cout << v << ' ';
        if (e >= m) cout << '\n';            // muchie fictivă: aici se rupe ciclul
    }
    if (impare.empty()) cout << '\n';
}
// #endregion
