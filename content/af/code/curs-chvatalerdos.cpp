// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Conectivitatea K(G) prin flux maxim și numărul de independență alfa(G), pentru n <= 20.
int n, m;
vector<vector<int>> a;

// Numărul minim de vârfuri care separă s de t (neadiacente) = flux maxim în rețeaua
// în care fiecare vârf v este despărțit în v -> v + n, cu capacitatea 1.
int separare(int s, int t) {
    vector<vector<int>> r(2 * n, vector<int>(2 * n));
    for (int v = 0; v < n; ++v) r[v][v + n] = 1;
    for (int x = 0; x < n; ++x)
        for (int y = 0; y < n; ++y)
            if (a[x][y]) r[x + n][y] = n;      // „infinit”: tăietura folosește doar vârfuri
    int flux = 0;
    while (true) {
        vector<int> tata(2 * n, -1);
        queue<int> q;
        q.push(s + n);
        tata[s + n] = s + n;
        while (!q.empty() && tata[t] == -1) {
            int u = q.front();
            q.pop();
            for (int v = 0; v < 2 * n; ++v)
                if (r[u][v] > 0 && tata[v] == -1) tata[v] = u, q.push(v);
        }
        if (tata[t] == -1) return flux;
        for (int v = t; v != s + n; v = tata[v]) --r[tata[v]][v], ++r[v][tata[v]];
        ++flux;
    }
}

int main() {
    cin >> n >> m;
    a.assign(n, vector<int>(n));
    for (int x, y; m--;) {
        cin >> x >> y;
        a[x - 1][y - 1] = a[y - 1][x - 1] = 1;
    }
    int K = n - 1;                             // graful complet nu are tăietură de vârfuri
    for (int x = 0; x < n; ++x)
        for (int y = x + 1; y < n; ++y)
            if (!a[x][y]) K = min(K, separare(x, y));

    int alfa = 0;
    for (int mask = 0; mask < (1 << n); ++mask) {
        bool independenta = true;
        for (int x = 0; x < n && independenta; ++x)
            for (int y = x + 1; y < n; ++y)
                if ((mask >> x & 1) && (mask >> y & 1) && a[x][y]) { independenta = false; break; }
        if (independenta) alfa = max(alfa, __builtin_popcount(mask));
    }
    cout << "K = " << K << "\nalfa = " << alfa << '\n';
    cout << (n >= 3 && K >= alfa ? "hamiltonian, din teorema\n" : "teorema nu se aplica\n");
}
// #endregion
