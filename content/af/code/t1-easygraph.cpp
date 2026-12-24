// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("easygraph.in");
    ofstream fout("easygraph.out");
    int t;
    fin >> t;
    while (t--) {
        int n, m;
        fin >> n >> m;
        vector<long long> val(n + 1), best(n + 1, 0);   // best[v] = cea mai bună sumă a unui drum care se oprește chiar înaintea lui v, sau 0
        vector<int> deg(n + 1, 0);
        vector<vector<int>> G(n + 1);
        for (int i = 1; i <= n; ++i) fin >> val[i];
        for (int x, y; m--;) {
            fin >> x >> y;
            G[x].push_back(y);
            ++deg[y];
        }

        queue<int> q;
        for (int i = 1; i <= n; ++i)
            if (deg[i] == 0) q.push(i);

        long long ans = LLONG_MIN;
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            long long sum = val[u] + best[u];   // cel mai bun drum care se termină în u
            ans = max(ans, sum);
            for (int v : G[u]) {
                best[v] = max(best[v], sum);
                if (--deg[v] == 0) q.push(v);
            }
        }
        fout << ans << '\n';
    }
}
// #endregion
