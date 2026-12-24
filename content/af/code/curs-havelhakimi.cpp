// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<int, int>> s(n);        // (grad rămas, vârf)
    long long sum = 0;
    bool ok = true;
    for (int i = 0; i < n; ++i) {
        cin >> s[i].first;
        s[i].second = i + 1;
        sum += s[i].first;
        if (s[i].first > n - 1) ok = false;
    }
    if (sum % 2) ok = false;

    auto byDegree = [](const auto& a, const auto& b) { return a.first > b.first; };
    vector<pair<int, int>> edges;
    while (ok) {
        stable_sort(s.begin(), s.end(), byDegree);
        if (s.empty() || s[0].first == 0) break;    // doar zerouri: graful e gata
        auto [d, x] = s[0];
        s.erase(s.begin());
        for (int j = 0; j < d && ok; ++j) {
            edges.push_back({x, s[j].second});
            if (--s[j].first < 0) ok = false;
        }
    }

    if (!ok) {
        cout << "NU\n";
        return 0;
    }
    cout << "DA\n";
    for (auto [x, y] : edges) cout << x << ' ' << y << '\n';
}
// #endregion
