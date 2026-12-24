// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Graf simplu: teorema Havel-Hakimi, fără construcție.
bool simpleGraph(vector<int> d) {
    while (true) {
        sort(d.rbegin(), d.rend());
        if (d.empty() || d[0] == 0) return true;
        int k = d[0];
        d.erase(d.begin());
        if (k > (int)d.size()) return false;
        for (int i = 0; i < k; ++i)
            if (--d[i] < 0) return false;
    }
}

int main() {
    int n;
    cin >> n;
    vector<int> d(n);
    for (int& x : d) cin >> x;
    long long sum = accumulate(d.begin(), d.end(), 0LL);

    bool multigraph = sum % 2 == 0;     // cu bucle și muchii multiple
    bool tree = n == 1 ? d[0] == 0
                       : sum == 2LL * (n - 1) && *min_element(d.begin(), d.end()) >= 1;

    cout << "graf: " << (simpleGraph(d) ? "DA" : "NU") << '\n'
         << "multigraf: " << (multigraph ? "DA" : "NU") << '\n'
         << "arbore: " << (tree ? "DA" : "NU") << '\n';
}
// #endregion
