// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    ifstream fin("biom.in");
    ofstream fout("biom.out");

    int n, a, b, c, d;
    string s;
    fin >> n >> a >> b >> c >> d >> s;

    // prev[i], next[i] = cea mai apropiată poziție cu aceeași literă, la stânga și la dreapta
    vector<int> prev(n, -1), next(n, -1), last(26, -1);
    for (int i = 0; i < n; ++i) {
        int &p = last[s[i] - 'a'];
        if (p != -1) {
            prev[i] = p;
            next[p] = i;
        }
        p = i;
    }

    using Stare = pair<long long, int>;
    vector<long long> dist(n, INF);
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    dist[0] = 0;
    Q.push({0, 0});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (du > dist[u]) continue;            // intrare veche
        if (u == n - 1) break;                 // destinația a fost selectată
        pair<int, int> arce[] = {{u + 1, a}, {u - 1, b}, {next[u], c}, {prev[u], d}};
        for (auto [v, cost] : arce) {
            if (v < 0 || v >= n) continue;
            if (du + cost < dist[v]) {
                dist[v] = du + cost;
                Q.push({dist[v], v});
            }
        }
    }

    fout << dist[n - 1];
}
// #endregion
