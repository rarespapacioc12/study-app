// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<long long> d(n);
    for (auto& x : d) cin >> x;
    sort(d.rbegin(), d.rend());

    if (accumulate(d.begin(), d.end(), 0LL) % 2) {
        cout << "NU: suma este impara\n";
        return 0;
    }
    long long left = 0;
    for (long long k = 1; k <= n; ++k) {
        left += d[k - 1];
        long long right = k * (k - 1);
        for (int i = k; i < n; ++i) right += min(d[i], k);
        if (left > right) {
            cout << "NU: k=" << k << ", " << left << " > " << right << '\n';
            return 0;
        }
    }
    cout << "DA\n";
}
// #endregion
