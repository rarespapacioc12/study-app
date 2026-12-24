// #region solutie
#include <bits/stdc++.h>
using namespace std;

map<string, vector<string>> G;   // succesorii, în ordinea citirii
map<string, int> d, f;           // timpii de intrare și de ieșire
map<string, string> tata;
int timp = 0;
vector<array<string, 3>> tipuri;

void dfs(string u) {
    d[u] = ++timp;
    for (string v : G[u]) {
        string tip;
        if (!d.count(v)) {
            tip = "arbore";
            tata[v] = u;
            dfs(v);
        } else if (!f.count(v)) tip = "inapoi";       // v este încă gri
        else if (d[u] < d[v]) tip = "inainte";        // v negru, descendent
        else tip = "transversal";                     // v negru, terminat înainte de u
        tipuri.push_back({u, v, tip});
    }
    f[u] = ++timp;
}

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> V(n);   // ordinea în care se încearcă rădăcinile
    for (string& v : V) cin >> v;
    for (string x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
    }
    for (string v : V) {
        if (!d.count(v)) {
            tata[v] = "-";
            dfs(v);
        }
    }
    for (string v : V) cout << v << ' ' << d[v] << ' ' << f[v] << ' ' << tata[v] << '\n';
    for (auto& [u, v, tip] : tipuri) cout << u << ' ' << v << ' ' << tip << '\n';
}
// #endregion
