// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> M;
vector<int> col, best;   // col[i] = coloana aleasă pe linia i sau -1
vector<bool> ocupata;

int cate(const vector<int>& c) { return n - count(c.begin(), c.end(), -1); }

void cauta(int i) {
    if (i == n) {
        if (cate(col) > cate(best)) best = col;
        return;
    }
    for (int j = 0; j < n; ++j) {
        if (!M[i][j] || ocupata[j]) continue;
        ocupata[j] = true;
        col[i] = j;
        cauta(i + 1);
        ocupata[j] = false;
    }
    col[i] = -1;   // nicio tură pe linia i
    cauta(i + 1);
}

int main() {
    cin >> n;
    M.assign(n, vector<int>(n));
    for (auto& linie : M)
        for (int& x : linie) cin >> x;
    col.assign(n, -1);
    best = col;
    ocupata.resize(n);
    cauta(0);
    cout << cate(best) << '\n';
    for (int i = 0; i < n; ++i)
        if (best[i] != -1) cout << i + 1 << ' ' << best[i] + 1 << '\n';
}
// #endregion
