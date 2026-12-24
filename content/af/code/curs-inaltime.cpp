// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> tata(n + 1, 0), h(n + 1, 0), nr(n + 1, 1);
    auto reprez = [&](int u) {   // fără compresie, ca h să fie chiar înălțimea
        while (tata[u] != 0) u = tata[u];
        return u;
    };
    for (int u, v; m--;) {
        cin >> u >> v;
        int ru = reprez(u), rv = reprez(v);
        if (ru == rv) continue;
        if (h[ru] > h[rv]) swap(ru, rv);
        tata[ru] = rv;
        nr[rv] += nr[ru];
        if (h[ru] == h[rv]) ++h[rv];
    }
    for (int i = 1; i <= n; ++i) cout << tata[i] << ' ';
    cout << '\n';
    for (int i = 1; i <= n; ++i)
        if (tata[i] == 0) cout << i << ' ' << h[i] << ' ' << nr[i] << '\n';   // rădăcină, înălțime, număr de vârfuri
}
// #endregion
