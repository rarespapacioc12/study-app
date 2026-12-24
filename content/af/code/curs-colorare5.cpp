// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Colorarea unui graf planar cu cel mult 5 culori. Ca la 6 culori, dar când cei 5 vecini
// colorați au culori diferite, eliberăm una inversând două culori pe o componentă.
int n, m;
vector<vector<int>> G;
vector<int> culoare;

// Vârfurile la care ajungem din x mergând doar prin culorile lui x și b.
vector<int> componenta(int x, int b) {
    int a = culoare[x];
    vector<bool> viz(n + 1);
    vector<int> comp = {x};
    viz[x] = true;
    for (size_t i = 0; i < comp.size(); ++i)
        for (int v : G[comp[i]])
            if (!viz[v] && (culoare[v] == a || culoare[v] == b)) viz[v] = true, comp.push_back(v);
    return comp;
}

int culoareLibera(int u) {
    vector<bool> ocupata(6);
    for (int v : G[u]) ocupata[culoare[v]] = true;
    for (int c = 1; c <= 5; ++c)
        if (!ocupata[c]) return c;
    return 0;
}

int main() {
    cin >> n >> m;
    G.resize(n + 1);
    vector<int> grad(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
        ++grad[x];
        ++grad[y];
    }
    vector<bool> pus(n + 1);
    vector<int> ordine;
    for (int v = 1; v <= n; ++v)
        if (grad[v] <= 5) pus[v] = true, ordine.push_back(v);
    for (size_t i = 0; i < ordine.size(); ++i)
        for (int v : G[ordine[i]])
            if (!pus[v] && --grad[v] <= 5) pus[v] = true, ordine.push_back(v);

    culoare.assign(n + 1, 0);
    bool ok = (int)ordine.size() == n;
    for (int i = n - 1; i >= 0 && ok; --i) {
        int u = ordine[i];
        vector<int> vecini;                    // vecinii deja colorați, cel mult 5
        for (int v : G[u])
            if (culoare[v]) vecini.push_back(v);
        for (int x : vecini)
            for (int y : vecini) {
                if (culoareLibera(u) || x == y) continue;
                int a = culoare[x], b = culoare[y];
                vector<int> comp = componenta(x, b);
                if (count(comp.begin(), comp.end(), y)) continue;   // x și y sunt legați
                for (int v : comp) culoare[v] = a + b - culoare[v]; // inversăm a și b
            }
        culoare[u] = culoareLibera(u);
        ok = culoare[u] != 0;
    }
    if (!ok) cout << "graful nu este planar\n";
    else for (int v = 1; v <= n; ++v) cout << culoare[v] << ' ';
    cout << '\n';
}
// #endregion
