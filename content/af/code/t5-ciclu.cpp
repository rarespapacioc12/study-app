// #region solutie
#include <bits/stdc++.h>
using namespace std;

const long long INF = 4e18;

struct Arc { int x, y; long long c; };

int main() {
    ifstream fin("ciclu.in");
    ofstream fout("ciclu.out");

    int n, m;
    fin >> n >> m;
    vector<Arc> arce(m);
    for (auto &[x, y, c] : arce) fin >> x >> y >> c;

    // dp[k][v] = costul minim al unui drum cu exact k arce care se termină în v (început oriunde)
    vector<vector<long long>> dp(n + 1, vector<long long>(n + 1, INF));
    fill(dp[0].begin(), dp[0].end(), 0);
    for (int k = 1; k <= n; ++k)
        for (auto [x, y, c] : arce)
            if (dp[k - 1][x] < INF) dp[k][y] = min(dp[k][y], dp[k - 1][x] + c);

    double rasp = numeric_limits<double>::infinity();
    for (int v = 1; v <= n; ++v) {
        if (dp[n][v] == INF) continue;
        double maxim = -numeric_limits<double>::infinity();
        for (int k = 0; k < n; ++k)
            if (dp[k][v] < INF) maxim = max(maxim, double(dp[n][v] - dp[k][v]) / (n - k));
        rasp = min(rasp, maxim);
    }

    fout << fixed << setprecision(2) << rasp;
}
// #endregion
