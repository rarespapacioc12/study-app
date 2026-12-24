// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    ifstream fin("catun.in");
    ofstream fout("catun.out");

    int n, m, k;
    fin >> n >> m >> k;

    // eticheta unui vârf = (distanța, fortăreața); perechile se compară lexicografic
    vector<pair<long long, int>> d(n + 1, {INF, 0});
    vector<bool> fortareata(n + 1);
    set<tuple<long long, int, int>> Q;         // (distanță, fortăreață, vârf)
    for (int x; k--;) {
        fin >> x;
        fortareata[x] = true;
        d[x] = {0, x};
        Q.insert({0, x, x});                   // toate fortărețele sunt surse
    }

    vector<vector<pair<int, int>>> G(n + 1);
    for (int x, y, c; m--;) {
        fin >> x >> y >> c;
        G[x].push_back({y, c});
        G[y].push_back({x, c});
    }

    while (!Q.empty()) {
        auto [du, f, u] = *Q.begin();
        Q.erase(Q.begin());
        for (auto [v, c] : G[u]) {
            pair<long long, int> nou = {du + c, f};
            if (nou < d[v]) {
                Q.erase({d[v].first, d[v].second, v});
                d[v] = nou;
                Q.insert({nou.first, nou.second, v});
            }
        }
    }

    for (int i = 1; i <= n; ++i) fout << (fortareata[i] ? 0 : d[i].second) << ' ';
}
// #endregion
