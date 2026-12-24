// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Verifică ipoteza teoremei Goodman-Hedetniemi: graf 2-conex, fără K1,3 și Z1 induse.
int n, m;
vector<vector<bool>> a;

bool conexFara(int scos) {
    vector<bool> viz(n + 1);
    vector<int> stiva = {scos == 1 ? 2 : 1};
    viz[stiva[0]] = true;
    int cate = 0;
    while (!stiva.empty()) {
        int u = stiva.back();
        stiva.pop_back();
        ++cate;
        for (int v = 1; v <= n; ++v)
            if (v != scos && a[u][v] && !viz[v]) viz[v] = true, stiva.push_back(v);
    }
    return cate == (scos ? n - 1 : n);
}

int main() {
    cin >> n >> m;
    a.assign(n + 1, vector<bool>(n + 1));
    for (int x, y; m--;) {
        cin >> x >> y;
        a[x][y] = a[y][x] = true;
    }
    bool doiConex = n >= 3;
    for (int v = 0; v <= n && doiConex; ++v) doiConex = conexFara(v);

    // un vârf c cu trei vecini x, y, z: contează câte muchii sunt între vecini
    bool k13 = false, z1 = false;
    for (int c = 1; c <= n; ++c)
        for (int x = 1; x <= n; ++x)
            for (int y = x + 1; y <= n; ++y)
                for (int z = y + 1; z <= n; ++z)
                    if (a[c][x] && a[c][y] && a[c][z]) {
                        int muchii = a[x][y] + a[y][z] + a[x][z];
                        if (muchii == 0) k13 = true;
                        if (muchii == 1) z1 = true;
                    }
    cout << "2-conex: " << (doiConex ? "da" : "nu") << "\nK1,3 indus: " << (k13 ? "da" : "nu")
         << "\nZ1 indus: " << (z1 ? "da" : "nu") << '\n';
    cout << (doiConex && !k13 && !z1 ? "hamiltonian, din teorema\n" : "teorema nu se aplica\n");
}
// #endregion
