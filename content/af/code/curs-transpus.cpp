// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> GT(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        GT[y].push_back(x);   // arcul (x, y) devine (y, x)
    }
    for (int i = 1; i <= n; ++i) {
        sort(GT[i].begin(), GT[i].end());
        cout << i << ':';
        for (int j : GT[i]) cout << ' ' << j;
        cout << '\n';
    }
}
// #endregion
