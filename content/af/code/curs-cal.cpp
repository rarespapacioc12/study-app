// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    string a, b;   // de exemplu 8 a1 h8
    cin >> n >> a >> b;
    auto coloana = [](const string& s) { return s[0] - 'a'; };
    auto linie = [](const string& s) { return stoi(s.substr(1)) - 1; };

    const int dx[] = {1, 2, 2, 1, -1, -2, -2, -1}, dy[] = {2, 1, -1, -2, -2, -1, 1, 2};
    vector<vector<int>> d(n, vector<int>(n, -1));
    queue<pair<int, int>> q;
    d[coloana(a)][linie(a)] = 0;
    q.push({coloana(a), linie(a)});
    while (!q.empty()) {
        auto [x, y] = q.front();
        q.pop();
        for (int k = 0; k < 8; ++k) {
            int u = x + dx[k], v = y + dy[k];
            if (u < 0 || v < 0 || u >= n || v >= n || d[u][v] != -1) continue;
            d[u][v] = d[x][y] + 1;
            q.push({u, v});
        }
    }
    cout << d[coloana(b)][linie(b)] << '\n';
}
// #endregion
