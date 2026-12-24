// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<pair<int, int>>> G;   // (vecin, numărul muchiei)
vector<bool> vizNod, vizMuchie;
vector<array<int, 3>> sol;

// Împerechează muchiile rămase la u; întoarce true dacă a folosit și muchia (tata, u).
bool dfs(int u, int tata) {
    vizNod[u] = true;
    vector<int> ramase;   // capetele muchiilor care îi revin lui u
    for (auto [v, id] : G[u]) {
        if (vizMuchie[id]) continue;
        vizMuchie[id] = true;
        if (vizNod[v] || !dfs(v, u)) ramase.push_back(v);
    }

    bool folosita = ramase.size() % 2 == 1 && tata != 0;
    if (folosita) ramase.push_back(tata);
    for (size_t i = 0; i + 1 < ramase.size(); i += 2)
        sol.push_back({ramase[i], u, ramase[i + 1]});
    return folosita;
}

int main() {
    ifstream fin("drumuri.in");
    ofstream fout("drumuri.out");

    int n, m;
    fin >> n >> m;
    G.resize(n + 1);
    vizNod.resize(n + 1);
    vizMuchie.resize(m + 1);
    for (int i = 1, x, y; i <= m; ++i) {
        fin >> x >> y;
        G[x].push_back({y, i});
        G[y].push_back({x, i});
    }

    if (m % 2 == 1) {
        fout << 0;
        return 0;
    }
    dfs(1, 0);
    fout << "1\n";
    for (auto [x, y, z] : sol) fout << x << ' ' << y << ' ' << z << '\n';
}
// #endregion
