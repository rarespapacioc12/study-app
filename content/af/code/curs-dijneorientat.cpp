// #region solutie
#include <bits/stdc++.h>
using namespace std;

const int INF = 1e9;

struct Muchie { int x, y, c; };

int radacina(vector<int> &p, int x) { return p[x] == x ? x : p[x] = radacina(p, p[x]); }

// Dijkstra în graful neorientat cu muchiile date: fiecare muchie devine două arce opuse
vector<int> dijkstra(int n, const vector<Muchie> &muchii, int s) {
    vector<vector<pair<int, int>>> G(n + 1);
    for (auto [x, y, c] : muchii) {
        G[x].push_back({y, c});
        G[y].push_back({x, c});
    }
    using Stare = pair<int, int>;
    vector<int> d(n + 1, INF);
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

// Intrare: n m s, apoi m muchii ale unui graf neorientat conex.
// Ieșire: distanțele din s în graf, costul unui arbore parțial de cost minim, distanțele din s în acel arbore.
int main() {
    int n, m, s;
    cin >> n >> m >> s;
    vector<Muchie> muchii(m), arbore;
    for (auto &[x, y, c] : muchii) cin >> x >> y >> c;
    auto dGraf = dijkstra(n, muchii, s);

    stable_sort(muchii.begin(), muchii.end(), [](auto a, auto b) { return a.c < b.c; });
    vector<int> p(n + 1);
    iota(p.begin(), p.end(), 0);
    int cost = 0;
    for (auto e : muchii) {
        int a = radacina(p, e.x), b = radacina(p, e.y);
        if (a == b) continue;
        p[a] = b;
        arbore.push_back(e);
        cost += e.c;
    }
    auto dArbore = dijkstra(n, arbore, s);

    for (int v = 1; v <= n; ++v) cout << dGraf[v] << ' ';
    cout << '\n' << cost << '\n';
    for (int v = 1; v <= n; ++v) cout << dArbore[v] << ' ';
}
// #endregion
