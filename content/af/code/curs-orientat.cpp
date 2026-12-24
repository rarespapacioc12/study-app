// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;                                // m >= 1
    cin >> n >> m;
    vector<vector<int>> g(n + 1);
    vector<int> dif(n + 1);                  // grad exterior - grad interior
    int start = 0;
    for (int i = 0, x, y; i < m; ++i) {
        cin >> x >> y;
        g[x].push_back(y);
        ++dif[x];
        --dif[y];
        start = x;
    }
    int plus = 0;
    bool bun = true;
    for (int v = 1; v <= n; ++v) {
        if (dif[v] == 1) { ++plus; start = v; }
        else if (dif[v] > 1 || dif[v] < -1) bun = false;
    }
    if (!bun || plus > 1) { cout << "NU\n"; return 0; }

    vector<int> stiva = {start}, traseu;
    while (!stiva.empty()) {
        int v = stiva.back();
        if (g[v].empty()) {
            traseu.push_back(v);
            stiva.pop_back();
        } else {
            stiva.push_back(g[v].back());
            g[v].pop_back();
        }
    }
    if (traseu.size() != m + 1) { cout << "NU\n"; return 0; }   // arce în mai multe componente
    reverse(traseu.begin(), traseu.end());   // la grafuri orientate, sensul contează
    cout << (plus ? "DRUM\n" : "CIRCUIT\n");
    for (int v : traseu) cout << v << ' ';
    cout << '\n';
}
// #endregion
