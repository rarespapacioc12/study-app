// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, l0, c0, l1, c1;   // dimensiuni, pornire, ieșire (numerotate de la 0)
    cin >> n >> m >> l0 >> c0 >> l1 >> c1;
    vector<vector<int>> zid(n, vector<int>(m)), d(n, vector<int>(m, -1));
    for (auto& linie : zid)
        for (int& x : linie) cin >> x;   // -1 = zid, 0 = liber

    const int dl[] = {-1, 0, 1, 0}, dc[] = {0, 1, 0, -1};
    vector<vector<pair<int, int>>> tata(n, vector<pair<int, int>>(m));
    queue<pair<int, int>> q;
    d[l0][c0] = 0;
    q.push({l0, c0});
    while (!q.empty()) {
        auto [l, c] = q.front();
        q.pop();
        for (int k = 0; k < 4; ++k) {
            int x = l + dl[k], y = c + dc[k];
            if (x < 0 || y < 0 || x >= n || y >= m || zid[x][y] == -1 || d[x][y] != -1) continue;
            d[x][y] = d[l][c] + 1;
            tata[x][y] = {l, c};
            q.push({x, y});
        }
    }

    cout << d[l1][c1] << '\n';   // -1 dacă ieșirea nu este accesibilă
    if (d[l1][c1] == -1) return 0;
    vector<pair<int, int>> drum{{l1, c1}};
    while (drum.back() != pair(l0, c0)) drum.push_back(tata[drum.back().first][drum.back().second]);
    reverse(drum.begin(), drum.end());
    for (auto [l, c] : drum) cout << l << ' ' << c << '\n';
}
// #endregion
