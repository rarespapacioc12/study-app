// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

struct Arc { int u, v; long long c; };

int main() {
    int n, m, s;
    cin >> n >> m >> s;
    vector<Arc> arce(m);
    for (auto &[u, v, c] : arce) cin >> u >> v >> c;

    vector<long long> d(n + 1, INF);
    vector<int> tata(n + 1);
    d[s] = 0;
    int x = 0;                           // ultimul vârf actualizat în etapa curentă
    for (int etapa = 1; etapa <= n; ++etapa) {
        x = 0;
        for (auto [u, v, c] : arce)
            if (d[u] < INF && d[u] + c < d[v]) {
                d[v] = d[u] + c;
                tata[v] = u;
                x = v;
            }
    }
    if (!x) {                            // nicio actualizare la etapa n
        cout << "NU";
        return 0;
    }

    for (int i = 1; i <= n; ++i) x = tata[x];   // acum x este sigur pe circuit
    vector<int> circuit = {x};
    for (int v = tata[x]; v != x; v = tata[v]) circuit.push_back(v);
    circuit.push_back(x);
    reverse(circuit.begin(), circuit.end());
    for (int v : circuit) cout << v << ' ';
}
// #endregion
