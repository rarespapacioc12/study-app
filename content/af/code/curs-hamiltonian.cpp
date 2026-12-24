// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Citește un graf neorientat (n, m, muchii) și îi afișează: vârfurile critice,
// dacă este eulerian și un ciclu hamiltonian, găsit prin backtracking.
int n, m;
vector<vector<int>> G;
vector<int> lant;
vector<bool> vizitat;

int accesibile(int start, int scos) {          // câte vârfuri atingem din start fără „scos”
    vector<bool> viz(n + 1);
    vector<int> stiva = {start};
    viz[start] = true;
    int cate = 0;
    while (!stiva.empty()) {
        int u = stiva.back();
        stiva.pop_back();
        ++cate;
        for (int v : G[u])
            if (v != scos && !viz[v]) viz[v] = true, stiva.push_back(v);
    }
    return cate;
}

bool extinde() {
    int u = lant.back();
    if ((int)lant.size() == n)                 // toate vârfurile: mai trebuie muchia de închidere
        return n >= 3 && count(G[u].begin(), G[u].end(), lant[0]);
    for (int v : G[u])
        if (!vizitat[v]) {
            vizitat[v] = true;
            lant.push_back(v);
            if (extinde()) return true;
            lant.pop_back();
            vizitat[v] = false;
        }
    return false;
}

int main() {
    cin >> n >> m;
    G.resize(n + 1);
    for (int i = 0, x, y; i < m; ++i) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    bool conex = accesibile(1, 0) == n;

    cout << "critice:";
    for (int v = 1; conex && n > 2 && v <= n; ++v)
        if (accesibile(v == 1 ? 2 : 1, v) < n - 1) cout << ' ' << v;

    bool eulerian = conex;                     // aici cerem graf conex, fără vârfuri izolate
    for (int v = 1; v <= n; ++v) eulerian = eulerian && G[v].size() % 2 == 0;
    cout << "\neulerian: " << (eulerian ? "da" : "nu");

    vizitat.assign(n + 1, false);
    vizitat[1] = true;
    lant = {1};                                // ciclul poate începe din orice vârf
    if (conex && extinde()) {
        cout << "\nhamiltonian: da\n";
        for (int v : lant) cout << v << ' ';
        cout << 1 << '\n';
    } else {
        cout << "\nhamiltonian: nu\n";
    }
}
// #endregion
