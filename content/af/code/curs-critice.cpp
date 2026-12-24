// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> G;
vector<int> level, low;              // nivel și niv_min; nivel 0 = nevizitat
vector<pair<int, int>> bridges;
set<int> cutVertices;

void dfs(int i, int parent) {
    low[i] = level[i];
    int children = 0;
    for (int j : G[i]) {
        if (level[j] == 0) {                       // ij muchie de avansare
            level[j] = level[i] + 1;
            ++children;
            dfs(j, i);
            low[i] = min(low[i], low[j]);          // formula B
            if (low[j] > level[i]) bridges.push_back({i, j});
            if (parent && low[j] >= level[i]) cutVertices.insert(i);
        } else if (level[j] < level[i] - 1) {      // ij muchie de întoarcere
            low[i] = min(low[i], level[j]);        // formula A
        }
    }
    if (!parent && children >= 2) cutVertices.insert(i);
}

int main() {
    int n, m;
    cin >> n >> m;
    G.resize(n + 1);
    level.resize(n + 1);
    low.resize(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    for (auto& a : G) sort(a.begin(), a.end());   // vecinii în ordine crescătoare
    for (int i = 1; i <= n; ++i)
        if (level[i] == 0) {
            level[i] = 1;
            dfs(i, 0);
        }

    for (int i = 1; i <= n; ++i) cout << level[i] << '/' << low[i] << ' ';
    cout << "\nmuchii critice:";
    for (auto [i, j] : bridges) cout << ' ' << i << '-' << j;
    cout << "\npuncte critice:";
    for (int v : cutVertices) cout << ' ' << v;
    cout << '\n';
}
// #endregion
