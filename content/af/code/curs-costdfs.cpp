// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<pair<int, int>> E;
vector<vector<int>> L, A;
vector<bool> viz;
long long pasi;   // câte elemente ale reprezentării au fost citite

void cuMatrice(int u) {
    viz[u] = true;
    for (int v = 1; v <= n; ++v) {
        ++pasi;
        if (A[u][v] && !viz[v]) cuMatrice(v);
    }
}
void cuListe(int u) {
    viz[u] = true;
    for (int v : L[u]) {
        ++pasi;
        if (!viz[v]) cuListe(v);
    }
}
void cuMuchii(int u) {
    viz[u] = true;
    for (auto [x, y] : E) {   // nu știm unde sunt vecinii lui u: citim toată lista
        ++pasi;
        if (x == u && !viz[y]) cuMuchii(y);
        if (y == u && !viz[x]) cuMuchii(x);
    }
}

int main() {
    cin >> n >> m;
    A.assign(n + 1, vector<int>(n + 1));
    L.resize(n + 1);
    for (int x, y, i = 0; i < m; ++i) {
        cin >> x >> y;
        E.push_back({x, y});
        A[x][y] = A[y][x] = 1;
        L[x].push_back(y);
        L[y].push_back(x);
    }
    for (auto dfs : {cuMatrice, cuListe, cuMuchii}) {
        viz.assign(n + 1, false);
        pasi = 0;
        for (int i = 1; i <= n; ++i)
            if (!viz[i]) dfs(i);
        cout << pasi << '\n';
    }
}
// #endregion
