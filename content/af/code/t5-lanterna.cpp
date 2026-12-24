// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

struct Muchie { int v, timp, consum; };

int n;
vector<int> prietenos;
vector<vector<Muchie>> G;

// timpul minim de la 1 la n cu o lanternă de capacitate w; starea este (vârf, energie rămasă)
long long timpMinim(int w) {
    vector<vector<long long>> d(n + 1, vector<long long>(w + 1, INF));
    using Stare = tuple<long long, int, int>;
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    d[1][w] = 0;
    Q.push({0, 1, w});
    while (!Q.empty()) {
        auto [du, u, energie] = Q.top();
        Q.pop();
        if (du > d[u][energie]) continue;
        if (u == n) return du;             // prima stare selectată din n are timpul minim
        for (auto [v, timp, consum] : G[u]) {
            if (energie < consum) continue;
            int e = prietenos[v] ? w : energie - consum;
            if (du + timp < d[v][e]) {
                d[v][e] = du + timp;
                Q.push({d[v][e], v, e});
            }
        }
    }
    return INF;
}

int main() {
    ifstream fin("lanterna.in");
    ofstream fout("lanterna.out");

    int k, m;
    fin >> n >> k;
    prietenos.resize(n + 1);
    G.resize(n + 1);
    for (int i = 1; i <= n; ++i) fin >> prietenos[i];
    fin >> m;
    for (int x, y, timp, consum; m--;) {
        fin >> x >> y >> timp >> consum;
        G[x].push_back({y, timp, consum});
        G[y].push_back({x, timp, consum});
    }

    long long tmin = timpMinim(k);
    int st = 0, dr = k;                    // răspunsul este mereu în [st, dr]
    while (st < dr) {
        int mij = (st + dr) / 2;
        if (timpMinim(mij) == tmin) dr = mij;
        else st = mij + 1;
    }
    fout << tmin << ' ' << st;
}
// #endregion
