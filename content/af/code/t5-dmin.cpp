// #region solutie
#include <bits/stdc++.h>
using namespace std;

const int MOD = 104659;

// Produs exact, ca număr mare în baza 2^32 (cifra cea mai puțin semnificativă prima).
struct Produs {
    vector<uint32_t> cifre;   // fără cifre = infinit

    Produs operator*(uint32_t c) const {
        Produs r;
        uint64_t t = 0;
        for (uint32_t x : cifre) {
            t += (uint64_t)x * c;
            r.cifre.push_back((uint32_t)t);
            t >>= 32;
        }
        if (t) r.cifre.push_back((uint32_t)t);
        return r;
    }
    bool operator==(const Produs &o) const { return cifre == o.cifre; }
    bool operator<(const Produs &o) const {
        if (cifre.empty() || o.cifre.empty()) return !cifre.empty();
        if (cifre.size() != o.cifre.size()) return cifre.size() < o.cifre.size();
        return lexicographical_compare(cifre.rbegin(), cifre.rend(), o.cifre.rbegin(), o.cifre.rend());
    }
};

int main() {
    ifstream fin("dmin.in");
    ofstream fout("dmin.out");

    int n, m;
    fin >> n >> m;
    vector<vector<pair<int, uint32_t>>> G(n + 1);
    for (int x, y, c; m--;) {
        fin >> x >> y >> c;   // c >= 2
        G[x].push_back({y, c});
        G[y].push_back({x, c});
    }

    using Stare = pair<Produs, int>;
    auto maiMare = [](const Stare &a, const Stare &b) { return b.first < a.first; };
    priority_queue<Stare, vector<Stare>, decltype(maiMare)> Q(maiMare);
    vector<Produs> d(n + 1);     // d[x] = produsul minim al unui drum de la 1 la x
    vector<int> nr(n + 1, 0);    // nr[x] = câte drumuri au produsul d[x], modulo MOD
    d[1].cifre = {1};
    nr[1] = 1;
    Q.push({d[1], 1});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (d[u] < du) continue;   // intrare veche: fiecare vârf se prelucrează o singură dată
        for (auto [v, c] : G[u]) {
            Produs nou = du * c;
            if (nou < d[v]) {
                d[v] = nou;
                nr[v] = nr[u];
                Q.push({nou, v});
            } else if (nou == d[v]) {
                nr[v] = (nr[v] + nr[u]) % MOD;
            }
        }
    }

    for (int i = 2; i <= n; ++i) fout << nr[i] << ' ';
}
// #endregion
