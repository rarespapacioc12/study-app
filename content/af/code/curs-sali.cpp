// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<array<int, 3>> conf(n);   // (început, sfârșit, număr)
    for (int i = 0; i < n; ++i) {
        cin >> conf[i][0] >> conf[i][1];
        conf[i][2] = i;
    }
    sort(conf.begin(), conf.end());

    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> libera;   // (când se eliberează, sala)
    vector<int> sala(n);
    int sali = 0;
    for (auto [a, b, i] : conf) {
        if (!libera.empty() && libera.top().first <= a) {   // refolosim o sală liberă
            sala[i] = libera.top().second;
            libera.pop();
        } else sala[i] = ++sali;
        libera.push({b, sala[i]});
    }
    cout << sali << '\n';
    for (int s : sala) cout << s << ' ';
}
// #endregion
