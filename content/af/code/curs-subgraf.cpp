// #region solutie
#include <bits/stdc++.h>
using namespace std;

using Muchie = pair<int, int>;

void citeste(set<int>& V, set<Muchie>& E) {
    int n, m;
    cin >> n >> m;
    for (int x; n--;) {
        cin >> x;
        V.insert(x);
    }
    for (int x, y; m--;) {
        cin >> x >> y;
        E.insert(minmax(x, y));
    }
}

int main() {
    set<int> V, V1;
    set<Muchie> E, E1, indus;
    citeste(V, E);
    citeste(V1, E1);

    for (auto [x, y] : E)
        if (V1.count(x) && V1.count(y)) indus.insert({x, y});

    bool subgraf = includes(V.begin(), V.end(), V1.begin(), V1.end()) &&
                   includes(E.begin(), E.end(), E1.begin(), E1.end());
    auto scrie = [](string nume, bool da) { cout << nume << ' ' << (da ? "DA" : "NU") << '\n'; };
    scrie("subgraf", subgraf);
    scrie("partial", subgraf && V1 == V);
    scrie("indus", subgraf && E1 == indus);
}
// #endregion
