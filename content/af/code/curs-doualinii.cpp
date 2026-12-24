// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Doar distanța de editare, cu două linii de memorie: O(nm) timp, O(min(n, m)) spațiu.
int main() {
    string a, b;
    getline(cin, a);
    getline(cin, b);
    if (a.size() < b.size()) swap(a, b);       // distanța este simetrică
    int n = a.size(), m = b.size();
    vector<int> sus(m + 1), jos(m + 1);
    iota(sus.begin(), sus.end(), 0);
    for (int i = 1; i <= n; ++i) {
        jos[0] = i;
        for (int j = 1; j <= m; ++j)
            jos[j] = a[i - 1] == b[j - 1] ? sus[j - 1] : 1 + min({sus[j], jos[j - 1], sus[j - 1]});
        swap(sus, jos);
    }
    cout << sus[m] << '\n';
}
// #endregion
