// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<int> tata, h;

int Reprez(int u) {   // cu compresie de cale
    if (tata[u] == 0) return u;
    return tata[u] = Reprez(tata[u]);
}

void Reuneste(int u, int v) {   // reuniune ponderată, ca în curs
    int ru = Reprez(u), rv = Reprez(v);
    if (h[ru] > h[rv]) tata[rv] = ru;
    else {
        tata[ru] = rv;
        if (h[ru] == h[rv]) ++h[rv];
    }
}

int main() {
    int n, m;
    cin >> n >> m;
    vector<array<int, 3>> E(m);   // cost, u, v
    for (auto& [c, u, v] : E) cin >> u >> v >> c;
    stable_sort(E.begin(), E.end(), [](auto& a, auto& b) { return a[0] < b[0]; });

    tata.assign(n + 1, 0);
    h.assign(n + 1, 0);
    int alese = 0, cost = 0;
    for (auto [c, u, v] : E) {
        if (alese == n - 1) break;
        bool alege = Reprez(u) != Reprez(v);
        if (alege) {
            Reuneste(u, v);
            ++alese;
            cost += c;
        }
        cout << u << ' ' << v << (alege ? " DA" : " NU") << " tata";
        for (int k = 1; k <= n; ++k) cout << ' ' << tata[k];
        cout << " h";
        for (int k = 1; k <= n; ++k) cout << ' ' << h[k];
        cout << '\n';
    }
    cout << cost << '\n';
}
// #endregion
