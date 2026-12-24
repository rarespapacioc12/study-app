// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Arc { int x, y; long long cf; };    // cf = capacitatea reziduală

int main() {
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    vector<Arc> a;                         // arcul i și inversul lui, i ^ 1
    vector<vector<int>> G(n + 1);
    for (int i = 0, x, y, c; i < m; ++i) {
        cin >> x >> y >> c;
        G[x].push_back(a.size()); a.push_back({x, y, c});
        G[y].push_back(a.size()); a.push_back({y, x, 0});
    }
    for (auto& l : G)                      // vecinii în ordine crescătoare
        stable_sort(l.begin(), l.end(), [&](int i, int j) { return a[i].y < a[j].y; });

    long long flux = 0;
    vector<int> din;                       // din[v] = arcul prin care am ajuns în v
    while (true) {
        din.assign(n + 1, -1);
        din[s] = -2;
        queue<int> q;
        q.push(s);
        while (!q.empty() && din[t] == -1) {
            int x = q.front();
            q.pop();
            for (int i : G[x])
                if (a[i].cf > 0 && din[a[i].y] == -1) {
                    din[a[i].y] = i;
                    q.push(a[i].y);
                }
        }
        if (din[t] == -1) break;           // nu mai există drum de creștere

        vector<int> drum = {t};
        long long f = LLONG_MAX;
        for (int v = t; v != s; v = a[din[v]].x) {
            f = min(f, a[din[v]].cf);
            drum.push_back(a[din[v]].x);
        }
        for (int v = t; v != s; v = a[din[v]].x) {
            a[din[v]].cf -= f;
            a[din[v] ^ 1].cf += f;
        }
        flux += f;
        cout << f << ':';
        for (int i = drum.size() - 1; i >= 0; --i) cout << ' ' << drum[i];
        cout << '\n';
    }

    cout << "flux " << flux << '\n';
    for (int i = 0; i < m; ++i)            // fluxul = capacitatea reziduală a arcului invers
        cout << a[2 * i].x << ' ' << a[2 * i].y << ' ' << a[2 * i + 1].cf << '\n';
    cout << "taietura";                    // vârfurile vizitate la ultimul BF
    for (int v = 1; v <= n; ++v) if (din[v] != -1) cout << ' ' << v;
    cout << '\n';
}
// #endregion
