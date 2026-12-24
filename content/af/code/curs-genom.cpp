// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int r, k;                                // r fragmente de lungime k >= 2
    cin >> r >> k;
    map<string, vector<string>> g;           // prefix de k - 1 litere -> sufixe de k - 1 litere
    map<string, int> dif;                    // grad exterior - grad interior
    for (int i = 0; i < r; ++i) {
        string f;
        cin >> f;
        g[f.substr(0, k - 1)].push_back(f.substr(1));
        ++dif[f.substr(0, k - 1)];
        --dif[f.substr(1)];
    }
    string start = g.begin()->first;
    int plus = 0;
    bool bun = true;
    for (auto& [v, d] : dif) {
        if (d == 1) { ++plus; start = v; }
        else if (d > 1 || d < -1) bun = false;
    }

    vector<string> stiva = {start}, drum;
    while (!stiva.empty()) {
        string v = stiva.back();
        if (g[v].empty()) {
            drum.push_back(v);
            stiva.pop_back();
        } else {
            stiva.push_back(g[v].back());
            g[v].pop_back();
        }
    }
    if (!bun || plus > 1 || drum.size() != r + 1) { cout << "NU\n"; return 0; }
    string s = drum.back();
    for (int i = int(drum.size()) - 2; i >= 0; --i) s += drum[i].back();
    cout << s << '\n';
}
// #endregion
