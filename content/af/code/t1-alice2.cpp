// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("alice2.in");
    ofstream fout("alice2.out");

    string s;
    fin >> s;
    int n = s.size();

    vector<vector<int>> G(n);
    vector<int> ultima(26, -1);   // ultima poziție a fiecărei litere
    auto muchie = [&](int x, int y) {
        G[x].push_back(y);
        G[y].push_back(x);
    };
    for (int i = 0; i < n; ++i) {
        if (i > 0) muchie(i - 1, i);
        int& p = ultima[s[i] - 'a'];
        if (p != -1) muchie(p, i);
        p = i;
    }

    vector<int> dist(n, -1);
    queue<int> q;
    dist[0] = 0;
    q.push(0);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : G[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
    }
    fout << dist[n - 1];
}
// #endregion
