// #region solutie
#include <bits/stdc++.h>
using namespace std;

struct Muchie { int u, v, c; };
int n;

// Lanț de la a la b în T fără muchia „interzisa”: întoarce indicii muchiilor (gol dacă nu există).
vector<int> lant(const vector<Muchie>& T, int a, int b, int interzisa) {
    vector<int> prin(n + 1, -1);   // muchia prin care am ajuns
    vector<bool> viz(n + 1, false);
    queue<int> q;
    viz[a] = true;
    q.push(a);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int i = 0; i < (int)T.size(); ++i) {
            if (i == interzisa || (T[i].u != u && T[i].v != u)) continue;
            int v = T[i].u + T[i].v - u;
            if (!viz[v]) {
                viz[v] = true;
                prin[v] = i;
                q.push(v);
            }
        }
    }
    vector<int> r;
    if (viz[b])
        for (int x = b; x != a; x = T[prin[x]].u + T[prin[x]].v - x) r.push_back(prin[x]);
    return r;
}

int cost(const vector<Muchie>& T) {
    int s = 0;
    for (auto& e : T) s += e.c;
    return s;
}

int algoritm1(vector<Muchie> T) {   // scoate cea mai ieftină muchie aflată într-un ciclu
    while (true) {
        int ales = -1;
        for (int i = 0; i < (int)T.size(); ++i)
            if ((ales == -1 || T[i].c < T[ales].c) && !lant(T, T[i].u, T[i].v, i).empty()) ales = i;
        if (ales == -1) return cost(T);
        T.erase(T.begin() + ales);
    }
}

int algoritm2(vector<Muchie> T) {   // ia un ciclu oarecare și scoate muchia lui maximă
    for (int i = 0; i < (int)T.size();) {
        vector<int> ciclu = lant(T, T[i].u, T[i].v, i);
        if (ciclu.empty()) { ++i; continue; }   // T[i] nu este în niciun ciclu și nici nu va mai fi
        int ales = i;
        for (int j : ciclu) if (T[j].c > T[ales].c) ales = j;
        T.erase(T.begin() + ales);
        if (ales < i) --i;
    }
    return cost(T);
}

int main() {
    int m;
    cin >> n >> m;
    vector<Muchie> G(m);
    for (auto& e : G) cin >> e.u >> e.v >> e.c;
    cout << algoritm1(G) << ' ' << algoritm2(G) << '\n';
}
// #endregion
