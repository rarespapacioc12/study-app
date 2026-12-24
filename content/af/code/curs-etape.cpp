// #region solutie
#include <bits/stdc++.h>
using namespace std;

int n, m, s, t;
vector<vector<int>> cf;
vector<int> drum, ales;
vector<bool> viz;

// Toate drumurile elementare s-t din graful rezidual; păstrează primul cel mai lung sau cel mai scurt.
void cauta(int x, bool lung) {
    drum.push_back(x);
    viz[x] = true;
    if (x == t) {
        if (ales.empty() || (lung ? drum.size() > ales.size() : drum.size() < ales.size())) ales = drum;
    } else {
        for (int y = 1; y <= n; ++y)
            if (!viz[y] && cf[x][y] > 0) cauta(y, lung);
    }
    viz[x] = false;
    drum.pop_back();
}

int etape(vector<vector<int>> c, bool lung, long long& flux) {
    cf = c;
    flux = 0;
    for (int pas = 0;; ++pas) {
        ales.clear();
        viz.assign(n + 1, false);
        cauta(s, lung);
        if (ales.empty()) return pas;
        int f = INT_MAX;
        for (size_t i = 1; i < ales.size(); ++i) f = min(f, cf[ales[i - 1]][ales[i]]);
        for (size_t i = 1; i < ales.size(); ++i) {
            cf[ales[i - 1]][ales[i]] -= f;
            cf[ales[i]][ales[i - 1]] += f;
        }
        flux += f;
    }
}

int main() {
    cin >> n >> m >> s >> t;
    vector<vector<int>> c(n + 1, vector<int>(n + 1));
    for (int x, y, cap; m--;) { cin >> x >> y >> cap; c[x][y] += cap; }
    long long f1, f2;
    int lung = etape(c, true, f1), scurt = etape(c, false, f2);
    cout << "flux " << f1 << ' ' << f2 << "\netape, lant lung: " << lung << "\netape, lant scurt: " << scurt << '\n';
}
// #endregion
