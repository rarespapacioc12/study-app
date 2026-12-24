// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Colorarea unui graf planar cu cel mult 6 culori: scoatem pe rând vârfuri de grad <= 5,
// apoi le colorăm în ordinea inversă scoaterii.
int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> G(n + 1);
    vector<int> grad(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
        ++grad[x];
        ++grad[y];
    }
    vector<bool> pus(n + 1);
    vector<int> ordine;                        // și coadă, și ordinea scoaterii
    for (int v = 1; v <= n; ++v)
        if (grad[v] <= 5) pus[v] = true, ordine.push_back(v);
    for (size_t i = 0; i < ordine.size(); ++i)
        for (int v : G[ordine[i]])
            if (!pus[v] && --grad[v] <= 5) pus[v] = true, ordine.push_back(v);
    if ((int)ordine.size() < n) {              // a rămas un subgraf cu toate gradele >= 6
        cout << "graful nu este planar\n";
        return 0;
    }
    vector<int> culoare(n + 1);                // 0 = necolorat
    for (int i = n - 1; i >= 0; --i) {
        int u = ordine[i];
        vector<bool> ocupata(7);
        for (int v : G[u]) ocupata[culoare[v]] = true;
        int c = 1;
        while (ocupata[c]) ++c;                // cel mult 5 vecini colorați, deci c <= 6
        culoare[u] = c;
    }
    for (int v = 1; v <= n; ++v) cout << culoare[v] << ' ';
    cout << '\n';
}
// #endregion
