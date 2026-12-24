// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<unordered_map<int, long long>> G;   // G[x][y] = capacitatea reziduală a arcului x -> y

// Arborele BF din s, doar pe arce cu capacitate reziduală pozitivă; t nu intră în arbore.
vector<int> bfs(int s, int t) {
    vector<int> tata(n + 1, 0);            // 0 = nevizitat
    tata[s] = s;
    queue<int> q;
    q.push(s);
    while (!q.empty()) {
        int x = q.front();
        q.pop();
        for (auto [y, c] : G[x])
            if (y != t && !tata[y] && c > 0) {
                tata[y] = x;
                q.push(y);
            }
    }
    return tata;
}

long long maxflow(int s, int t) {
    if (s == t) return 0;
    long long flux = 0;
    while (true) {
        vector<int> tata = bfs(s, t);
        long long adaugat = 0;
        // Fiecare vecin y al lui t aflat în arbore dă câte un drum s ... y t.
        for (auto [y, _] : G[t]) {
            if (!tata[y]) continue;
            long long f = G[y][t];
            for (int v = y; v != s && f > 0; v = tata[v]) f = min(f, G[tata[v]][v]);
            if (f <= 0) continue;
            G[y][t] -= f;
            G[t][y] += f;
            for (int v = y; v != s; v = tata[v]) {
                G[tata[v]][v] -= f;
                G[v][tata[v]] += f;
            }
            adaugat += f;
        }
        if (!adaugat) return flux;
        flux += adaugat;
    }
}

int main() {
    ifstream fin("maxflow.in");
    ofstream fout("maxflow.out");
    fin >> n >> m;
    G.resize(n + 1);
    for (int x, y, c; m--;) {
        fin >> x >> y >> c;
        G[x][y] += c;                      // arcele paralele se adună
        G[y][x] += 0;                      // arcul invers trebuie să existe
    }
    fout << maxflow(1, n) << '\n';
}
// #endregion
