// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Paduri {   // mulțimi disjuncte: reuniune ponderată + compresie de cale
    vector<int> tata, h;
    Paduri(int n) : tata(n + 1), h(n + 1, 0) { iota(tata.begin(), tata.end(), 0); }
    int reprez(int u) { return tata[u] == u ? u : tata[u] = reprez(tata[u]); }
    bool reuneste(int u, int v) {   // false dacă erau deja în aceeași mulțime
        u = reprez(u), v = reprez(v);
        if (u == v) return false;
        if (h[u] < h[v]) swap(u, v);
        tata[v] = u;
        if (h[u] == h[v]) ++h[u];
        return true;
    }
};

struct Muchie { int x, y, c; };

int n, m, timp;
vector<Muchie> E;
vector<vector<pair<int, int>>> G;   // graful componentelor: (vecin, indicele muchiei)
vector<int> intrare, jos, critice;

void dfs(int u, int muchieTata) {
    intrare[u] = jos[u] = ++timp;
    for (auto [v, id] : G[u]) {
        if (id == muchieTata) continue;   // după indice, fiindcă pot exista muchii multiple
        if (intrare[v]) jos[u] = min(jos[u], intrare[v]);
        else {
            dfs(v, id);
            jos[u] = min(jos[u], jos[v]);
            if (jos[v] > intrare[u]) critice.push_back(id);
        }
    }
}

// Pune în „critice” muchiile care apar în toți arborii parțiali de cost minim.
void cautaCritice() {
    Paduri p(n);
    G.resize(n + 1);
    intrare.assign(n + 1, 0);
    jos.assign(n + 1, 0);
    for (int i = 0, j; i < m; i = j) {
        vector<int> varfuri, folosite;
        for (j = i; j < m && E[j].c == E[i].c; ++j) {   // toate muchiile de același cost
            int u = p.reprez(E[j].x), v = p.reprez(E[j].y);
            if (u == v) continue;
            G[u].push_back({v, j});
            G[v].push_back({u, j});
            varfuri.insert(varfuri.end(), {u, v});
            folosite.push_back(j);
        }
        for (int u : varfuri) if (!intrare[u]) dfs(u, -1);
        for (int u : varfuri) {
            G[u].clear();
            intrare[u] = 0;
        }
        for (int k : folosite) p.reuneste(E[k].x, E[k].y);
    }
}

int main() {
    ifstream fin("esentiale.in");
    ofstream fout("esentiale.out");

    int cerinta;
    fin >> n >> m >> cerinta;
    E.resize(m);
    for (auto& e : E) fin >> e.x >> e.y >> e.c;
    sort(E.begin(), E.end(), [](const Muchie& a, const Muchie& b) { return a.c < b.c; });

    if (cerinta == 1) {
        Paduri p(n);
        long long cost = 0;
        for (const auto& e : E) if (p.reuneste(e.x, e.y)) cost += e.c;
        fout << cost;
    } else {
        cautaCritice();
        fout << critice.size();
    }
}
// #endregion
