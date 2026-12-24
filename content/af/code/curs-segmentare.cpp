// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Retea {
    struct Arc { int y; long long cf; };
    vector<Arc> a;                         // arcul i și inversul lui, i ^ 1
    vector<vector<int>> G;
    vector<bool> viz;
    Retea(int n) : G(n) {}
    void arc(int x, int y, long long c) {
        G[x].push_back(a.size()); a.push_back({y, c});
        G[y].push_back(a.size()); a.push_back({x, 0});
    }
    // Caută prin DF un s-t drum în graful rezidual și trimite pe el cât încape.
    long long creste(int x, int t, long long f) {
        if (x == t) return f;
        viz[x] = true;
        for (int i : G[x])
            if (a[i].cf > 0 && !viz[a[i].y])
                if (long long r = creste(a[i].y, t, min(f, a[i].cf))) {
                    a[i].cf -= r;
                    a[i ^ 1].cf += r;
                    return r;
                }
        return 0;
    }
    long long flux(int s, int t) {         // la final, viz = mulțimea X a unei tăieturi minime
        long long total = 0;
        while (true) {
            viz.assign(G.size(), false);
            long long r = creste(s, t, LLONG_MAX);
            if (!r) return total;
            total += r;
        }
    }
};

int main() {
    int n, m;
    cin >> n >> m;
    Retea N(n + 2);                        // s = 0, t = n + 1
    long long total = 0;
    for (int i = 1, f; i <= n; ++i) { cin >> f; N.arc(0, i, f); total += f; }
    for (int i = 1, b; i <= n; ++i) { cin >> b; N.arc(i, n + 1, b); total += b; }
    for (int i, j, p; m--;) { cin >> i >> j >> p; N.arc(i, j, p); N.arc(j, i, p); }
    cout << total - N.flux(0, n + 1) << '\n';     // q = suma(f + b) - r
    for (int i = 1; i <= n; ++i) cout << (N.viz[i] ? 'F' : 'B');
    cout << '\n';
}
// #endregion
