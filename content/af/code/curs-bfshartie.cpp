// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    string s;
    cin >> n >> m >> s;
    map<string, vector<string>> G;   // vecinii rămân în ordinea citirii
    for (string x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }

    map<string, int> d{{s, 0}};
    map<string, string> tata{{s, "-"}};
    deque<string> q{s};
    while (!q.empty()) {
        string u = q.front();
        q.pop_front();
        for (string v : G[u]) {
            if (!d.count(v)) {
                d[v] = d[u] + 1;
                tata[v] = u;
                q.push_back(v);
            }
        }
        cout << u << ':';   // vârful scos, apoi coada rămasă
        for (string v : q) cout << ' ' << v;
        cout << '\n';
    }
    for (auto [v, dist] : d) cout << v << ' ' << dist << ' ' << tata[v] << '\n';
}
// #endregion
