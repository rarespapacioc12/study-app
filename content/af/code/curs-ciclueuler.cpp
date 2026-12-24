// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;                                // m >= 1; sunt permise muchii multiple și bucle
    cin >> n >> m;
    vector<int> X(m), Y(m), grad(n + 1);
    vector<vector<int>> inc(n + 1);          // indicii muchiilor incidente
    for (int e = 0; e < m; ++e) {
        cin >> X[e] >> Y[e];
        inc[X[e]].push_back(e);
        inc[Y[e]].push_back(e);
        ++grad[X[e]];
        ++grad[Y[e]];
    }
    for (int d : grad)
        if (d % 2) { cout << "NU\n"; return 0; }

    vector<char> folosita(m);
    vector<int> stiva = {X[0]}, ciclu;
    while (!stiva.empty()) {
        int v = stiva.back();
        while (!inc[v].empty() && folosita[inc[v].back()]) inc[v].pop_back();
        if (inc[v].empty()) {                // d(v) = 0: v intră în ciclu
            ciclu.push_back(v);
            stiva.pop_back();
        } else {
            int e = inc[v].back();
            folosita[e] = true;
            stiva.push_back(X[e] ^ Y[e] ^ v);   // celălalt capăt
        }
    }
    if (ciclu.size() != m + 1) { cout << "NU\n"; return 0; }   // muchii în mai multe componente
    for (int v : ciclu) cout << v << ' ';
    cout << '\n';
}
// #endregion
