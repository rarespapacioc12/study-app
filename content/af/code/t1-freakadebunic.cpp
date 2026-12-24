// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> trupe;   // la final: câte trupe sunt în subarborele lui u
vector<int> sol;

void dfs(int u, int tata) {
    int ramuri = trupe[u];   // surse diferite de trupe: u însuși și fiecare fiu cu trupe
    for (int v : G[u]) {
        if (v == tata) continue;
        dfs(v, u);
        trupe[u] += trupe[v];
        ramuri += trupe[v] > 0;
    }
    if (ramuri >= 2) sol.push_back(u);
}

int main() {
    ifstream fin("freakadebunic.in");
    ofstream fout("freakadebunic.out");

    int n, k;
    fin >> n >> k;
    G.resize(n + 1);
    trupe.resize(n + 1);
    for (int x; k--;) {
        fin >> x;
        trupe[x] = 1;
    }
    for (int i = 1, x, y; i < n; ++i) {
        fin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }

    dfs(1, 0);

    sort(sol.begin(), sol.end());
    fout << sol.size() << '\n';
    for (int x : sol) fout << x << ' ';
}
// #endregion
