// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> culoare;   // 0 = nevizitat, apoi 1 sau 2
bool bipartit = true;

// Colorează componenta lui u și numără vârfurile fiecărei culori.
void dfs(int u, int c, long long nr[]) {
    culoare[u] = c;
    ++nr[c];
    for (int v : G[u]) {
        if (!culoare[v]) dfs(v, 3 - c, nr);
        else if (culoare[v] == c) bipartit = false;
    }
}

int main() {
    ifstream fin("brad.in");
    ofstream fout("brad.out");

    int cerinta, n, m;
    fin >> cerinta >> n >> m;
    G.resize(n + 1);
    culoare.resize(n + 1);
    for (int i = 0, x, y; i < m; ++i) {
        fin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }

    long long perechi = 0, inainte = 0;   // inainte = vârfuri în componentele anterioare
    for (int i = 1; i <= n; ++i) {
        if (culoare[i]) continue;
        long long nr[3] = {0, 0, 0};
        dfs(i, 1, nr);
        perechi += nr[1] * nr[2];                // în interiorul componentei
        perechi += (nr[1] + nr[2]) * inainte;    // cu orice vârf din altă componentă
        inainte += nr[1] + nr[2];
    }

    if (cerinta == 1) fout << (bipartit ? "DA" : "NU") << '\n';
    else fout << (bipartit ? perechi - m : 0) << '\n';
}
// #endregion
