// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("sate.in");
    ofstream fout("sate.out");

    int n, m, x, y;
    fin >> n >> m >> x >> y;
    vector<vector<pair<int, int>>> G(n + 1);
    for (int a, b, c; m--;) {
        fin >> a >> b >> c;
        G[a].push_back({b, c});    // b este la dreapta lui a
        G[b].push_back({a, -c});   // a este la stânga lui b
    }

    vector<long long> poz(n + 1);   // poziția față de x
    vector<bool> viz(n + 1);
    queue<int> q;
    viz[x] = true;
    q.push(x);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (auto [v, c] : G[u]) {
            if (!viz[v]) {
                viz[v] = true;
                poz[v] = poz[u] + c;
                q.push(v);
            }
        }
    }
    fout << llabs(poz[y]);
}
// #endregion
