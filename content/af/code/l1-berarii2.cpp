// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("berarii2.in");
    ofstream fout("berarii2.out");

    int n, m, p;
    fin >> n >> m >> p;
    vector<vector<int>> GT(n + 1);   // graful transpus
    for (int x, y; m--;) {
        fin >> x >> y;
        GT[y].push_back(x);
    }

    vector<bool> viz(n + 1);
    queue<int> q;
    for (int x; p--;) {   // toate berăriile sunt surse
        fin >> x;
        viz[x] = true;
        q.push(x);
    }
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : GT[u]) {
            if (!viz[v]) {
                viz[v] = true;
                q.push(v);
            }
        }
    }

    fout << count(viz.begin() + 1, viz.end(), false) << '\n';
    for (int i = 1; i <= n; ++i)
        if (!viz[i]) fout << i << '\n';
}
// #endregion
