// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("cablaj.in");
    ofstream fout("cablaj.out");

    int n;
    fin >> n;
    vector<double> x(n), y(n), d(n, numeric_limits<double>::infinity());
    for (int i = 0; i < n; ++i) fin >> x[i] >> y[i];

    // Prim cu vector: graful este complet, deci O(n^2) este mai bun decât un heap
    vector<bool> inArbore(n, false);
    double cost = 0;
    if (n > 0) d[0] = 0;
    for (int pas = 0; pas < n; ++pas) {
        int u = -1;
        for (int i = 0; i < n; ++i)
            if (!inArbore[i] && (u == -1 || d[i] < d[u])) u = i;
        inArbore[u] = true;
        cost += d[u];
        for (int v = 0; v < n; ++v)
            if (!inArbore[v]) d[v] = min(d[v], hypot(x[u] - x[v], y[u] - y[v]));
    }

    fout << fixed << setprecision(3) << cost;
}
// #endregion
