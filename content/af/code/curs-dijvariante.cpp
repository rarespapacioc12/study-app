// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;
using Graf = vector<vector<pair<int, int>>>;

// Varianta 1: Q ca vector de marcaje, O(n^2)
vector<long long> cuVector(const Graf &G, int s) {
    int n = G.size() - 1;
    vector<long long> d(n + 1, INF);
    vector<bool> selectat(n + 1);
    d[s] = 0;
    for (int pas = 1; pas <= n; ++pas) {
        int u = 0;
        for (int v = 1; v <= n; ++v)
            if (!selectat[v] && (u == 0 || d[v] < d[u])) u = v;
        if (d[u] == INF) break;
        selectat[u] = true;
        for (auto [v, c] : G[u]) d[v] = min(d[v], d[u] + c);
    }
    return d;
}

// Varianta 2: Q ca min-heap, cu intrări vechi ignorate la extragere, O(m log n)
vector<long long> cuHeap(const Graf &G, int s) {
    using Stare = pair<long long, int>;
    vector<long long> d(G.size(), INF);
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    d[s] = 0;
    Q.push({0, s});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (du > d[u]) continue;
        for (auto [v, c] : G[u]) {
            if (du + c < d[v]) {
                d[v] = du + c;
                Q.push({d[v], v});
            }
        }
    }
    return d;
}

// Intrare: n m s, apoi m arce (x y cost). Afișează distanțele, câte o linie pentru fiecare variantă.
int main() {
    int n, m, s;
    cin >> n >> m >> s;
    Graf G(n + 1);
    for (int x, y, c; m--;) {
        cin >> x >> y >> c;
        G[x].push_back({y, c});
    }
    for (auto &d : {cuVector(G, s), cuHeap(G, s)}) {
        for (int v = 1; v <= n; ++v) cout << (d[v] == INF ? "inf" : to_string(d[v])) << ' ';
        cout << '\n';
    }
}
// #endregion
