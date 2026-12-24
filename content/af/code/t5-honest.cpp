// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> G(n + 1);
    for (int x, y, c; m--;) {
        cin >> x >> y >> c;
        G[x].push_back({y, c});
        G[y].push_back({x, c});
    }

    // Dijkstra din n: d[v] = distanța dintre v și n; ordine = vârfurile crescător după d
    vector<long long> d(n + 1, INF);
    vector<int> ordine;
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    d[n] = 0;
    pq.push({0, n});
    while (!pq.empty()) {
        auto [dist, u] = pq.top();
        pq.pop();
        if (dist != d[u]) continue;   // intrare veche
        ordine.push_back(u);
        for (auto [v, c] : G[u])
            if (dist + c < d[v]) {
                d[v] = dist + c;
                pq.push({d[v], v});
            }
    }

    // drum maxim în DAG-ul arcelor u -> v cu d[u] < d[v]; ordine este o sortare topologică
    vector<long long> dp(n + 1);
    vector<int> tata(n + 1);
    for (int u : ordine)
        for (auto [v, c] : G[u])
            if (d[u] < d[v] && dp[u] + c > dp[v]) {
                dp[v] = dp[u] + c;
                tata[v] = u;
            }

    int start = max_element(dp.begin() + 1, dp.end()) - dp.begin();
    vector<int> drum;
    for (int v = start; v; v = tata[v]) drum.push_back(v);

    cout << dp[start] << ' ' << drum.size() << '\n';
    for (int v : drum) cout << v << ' ';
}
// #endregion
