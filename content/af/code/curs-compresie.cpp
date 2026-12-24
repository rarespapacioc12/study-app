// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<int> tata;

int Reprez(int u) {
    if (tata[u] == 0) return u;
    tata[u] = Reprez(tata[u]);   // la întoarcere, fiecare vârf de pe lanț devine fiu al rădăcinii
    return tata[u];
}

int main() {
    int n, u;
    cin >> n;
    tata.resize(n + 1);
    for (int i = 1; i <= n; ++i) cin >> tata[i];
    cin >> u;
    cout << Reprez(u) << '\n';
    for (int i = 1; i <= n; ++i) cout << tata[i] << ' ';
}
// #endregion
