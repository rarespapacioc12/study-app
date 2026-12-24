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
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    Retea N(n + 1);
    vector<pair<int, int>> pod(m);
    for (auto& [x, y] : pod) {
        int c;
        cin >> x >> y >> c;
        N.arc(x, y, c);
    }
    cout << N.flux(s, t) << '\n';          // costul minim = fluxul maxim
    for (auto [x, y] : pod)
        if (N.viz[x] && !N.viz[y]) cout << x << ' ' << y << '\n';
}
// #endregion
