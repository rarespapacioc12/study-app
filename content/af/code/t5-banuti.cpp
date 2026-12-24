// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

int main() {
    ifstream fin("banuti.in");
    ofstream fout("banuti.out");

    int n;
    fin >> n;
    vector<long long> monede(n);
    for (auto &x : monede) fin >> x;
    long long mn = *min_element(monede.begin(), monede.end());

    // pentru fiecare rest contează doar cea mai mică monedă cu acel rest
    map<long long, long long> utile;
    for (long long x : monede)
        if (x % mn != 0 && (!utile.count(x % mn) || x < utile[x % mn])) utile[x % mn] = x;

    // d[r] = cea mai mică sumă care se poate forma și dă restul r la împărțirea cu mn
    using Stare = pair<long long, long long>;
    vector<long long> d(mn, INF);
    priority_queue<Stare, vector<Stare>, greater<Stare>> Q;
    d[0] = 0;
    Q.push({0, 0});
    while (!Q.empty()) {
        auto [du, u] = Q.top();
        Q.pop();
        if (du > d[u]) continue;
        for (auto [rest, x] : utile) {
            long long v = (u + rest) % mn;
            if (du + x < d[v]) {
                d[v] = du + x;
                Q.push({d[v], v});
            }
        }
    }

    long long mx = *max_element(d.begin(), d.end());
    fout << (mx == INF ? -1 : mx - mn);
}
// #endregion
