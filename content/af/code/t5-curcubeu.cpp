// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<int> urm;   // urm[x] = un vârf mai aproape de prima poziție nevopsită >= x

int gaseste(int x) {
    int r = x;
    while (urm[r] != r) r = urm[r];
    while (urm[x] != r) x = exchange(urm[x], r);   // compresie de cale, fără recursie
    return r;
}

int main() {
    ifstream fin("curcubeu.in");
    ofstream fout("curcubeu.out");

    int n;
    fin >> n;
    vector<long long> a(n + 1), b(n + 1), c(n + 1);
    fin >> a[1] >> b[1] >> c[1];
    for (int i = 2; i < n; ++i) {
        a[i] = a[i - 1] * i % n;
        b[i] = b[i - 1] * i % n;
        c[i] = c[i - 1] * i % n;
    }

    urm.resize(n + 1);
    iota(urm.begin(), urm.end(), 0);   // n este santinelă: nu se vopsește niciodată
    vector<long long> culoare(n + 1, 0);
    for (int i = n - 1; i >= 1; --i) {   // de la ultima operație spre prima
        auto [st, dr] = minmax(a[i], b[i]);
        for (int poz = gaseste(max(st, 1LL)); poz <= dr; poz = gaseste(poz)) {
            culoare[poz] = c[i];
            urm[poz] = poz + 1;
        }
    }

    for (int i = 1; i < n; ++i) fout << culoare[i] << '\n';
}
// #endregion
