// #region solutie
#include <bits/stdc++.h>
using namespace std;

vector<int> G[26];
int state[26];             // 0 = nevizitat, 1 = în lucru, 2 = terminat
bool hasCycle = false;
string order;              // literele, în ordinea terminării

void dfs(int u) {
    state[u] = 1;
    for (int v : G[u]) {
        if (state[v] == 1) hasCycle = true;   // arc către un vârf în lucru: circuit
        else if (state[v] == 0) dfs(v);
    }
    state[u] = 2;
    order.push_back(char('a' + u));
}

int main() {
    int n;
    cin >> n;
    vector<string> words(n);
    for (string& w : words) cin >> w;

    for (int i = 0; i + 1 < n; ++i) {
        const string &a = words[i], &b = words[i + 1];
        size_t k = 0;
        while (k < min(a.size(), b.size()) && a[k] == b[k]) ++k;
        if (k < min(a.size(), b.size())) {
            G[a[k] - 'a'].push_back(b[k] - 'a');   // prima diferență: a[k] înaintea lui b[k]
        } else if (a.size() > b.size()) {          // b este prefix propriu al lui a
            cout << "Impossible\n";
            return 0;
        }
    }

    for (int c = 0; c < 26; ++c)
        if (state[c] == 0) dfs(c);

    if (hasCycle) {
        cout << "Impossible\n";
    } else {
        reverse(order.begin(), order.end());
        cout << order << '\n';
    }
}
// #endregion
