// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Arc { int x, y; long long cf, cost; };
int n, m, s, t;
vector<Arc> a;                             // arcul i și inversul lui, i ^ 1

// Faza 1: flux maxim oarecare (Edmonds-Karp), fără să ne uităm la costuri.
long long fluxMaxim() {
    long long F = 0;
    while (true) {
        vector<int> din(n + 1, -1);
        vector<bool> viz(n + 1);
        queue<int> q;
        q.push(s);
        viz[s] = true;
        while (!q.empty()) {
            int x = q.front();
            q.pop();
            for (size_t i = 0; i < a.size(); ++i)
                if (a[i].x == x && a[i].cf > 0 && !viz[a[i].y]) {
                    viz[a[i].y] = true;
                    din[a[i].y] = i;
                    q.push(a[i].y);
                }
        }
        if (!viz[t]) return F;
        long long f = LLONG_MAX;
        for (int v = t; v != s; v = a[din[v]].x) f = min(f, a[din[v]].cf);
        for (int v = t; v != s; v = a[din[v]].x) { a[din[v]].cf -= f; a[din[v] ^ 1].cf += f; }
        F += f;
    }
}

// Faza 2: arcele unui ciclu de cost negativ din toată rețeaua reziduală (vid dacă nu există).
vector<int> cicluNegativ() {
    vector<long long> d(n + 1, 0);         // ca dintr-o sursă virtuală
    vector<int> din(n + 1, -1);
    int ultim = 0;
    for (int pas = 1; pas <= n; ++pas) {
        ultim = 0;
        for (size_t i = 0; i < a.size(); ++i)
            if (a[i].cf > 0 && d[a[i].x] + a[i].cost < d[a[i].y]) {
                d[a[i].y] = d[a[i].x] + a[i].cost;
                din[a[i].y] = i;
                ultim = a[i].y;
            }
        if (!ultim) return {};
    }
    for (int k = 0; k < n; ++k) ultim = a[din[ultim]].x;       // sigur pe ciclu
    vector<int> ciclu;
    int v = ultim;
    do {
        ciclu.push_back(din[v]);
        v = a[din[v]].x;
    } while (v != ultim);
    return ciclu;
}

long long cost() {
    long long C = 0;
    for (size_t i = 0; i < a.size(); i += 2) C += a[i].cost * a[i + 1].cf;
    return C;
}

int main() {
    cin >> n >> m >> s >> t;
    for (int x, y, cap, c; m--;) {
        cin >> x >> y >> cap >> c;
        a.push_back({x, y, cap, c});
        a.push_back({y, x, 0, -c});
    }
    long long F = fluxMaxim();
    cout << "faza 1: F = " << F << ", C = " << cost() << '\n';
    while (true) {
        vector<int> Q = cicluNegativ();
        if (Q.empty()) break;
        long long f = LLONG_MAX;
        for (int i : Q) f = min(f, a[i].cf);
        for (int i : Q) { a[i].cf -= f; a[i ^ 1].cf += f; }
    }
    cout << "faza 2: F = " << F << ", C = " << cost() << '\n';
}
// #endregion
