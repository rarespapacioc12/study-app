// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Fețele unei hărți desenate cu segmente: citește n, m, coordonatele și muchiile unui graf
// planar conex; afișează numărul de fețe, gradele lor sortate și |V| - |E| + |F|.
int main() {
    int n, m;
    cin >> n >> m;
    vector<double> x(n + 1), y(n + 1);
    for (int i = 1; i <= n; ++i) cin >> x[i] >> y[i];
    vector<vector<int>> G(n + 1);
    for (int i = 0, u, v; i < m; ++i) {
        cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    for (int u = 1; u <= n; ++u)               // vecinii în ordinea unghiurilor din jurul lui u
        sort(G[u].begin(), G[u].end(), [&](int p, int q) {
            return atan2(y[p] - y[u], x[p] - x[u]) < atan2(y[q] - y[u], x[q] - x[u]);
        });
    // Fiecare muchie se parcurge o dată în fiecare sens. Din u -> v continuăm cu
    // vecinul lui v aflat imediat înaintea lui u: rămânem pe frontiera aceleiași fețe.
    set<pair<int, int>> folosit;
    vector<int> grade;
    for (int s = 1; s <= n; ++s)
        for (int t : G[s]) {
            int u = s, v = t, grad = 0;
            while (folosit.insert({u, v}).second) {
                ++grad;
                int poz = find(G[v].begin(), G[v].end(), u) - G[v].begin();
                int w = G[v][(poz + G[v].size() - 1) % G[v].size()];
                u = v;
                v = w;
            }
            if (grad) grade.push_back(grad);
        }
    if (m == 0) grade.push_back(0);            // un singur vârf: doar fața exterioară
    sort(grade.begin(), grade.end());
    cout << "fete: " << grade.size() << "\ngrade:";
    for (int g : grade) cout << ' ' << g;
    cout << "\nV - E + F = " << n - m + (int)grade.size() << '\n';
}
// #endregion
