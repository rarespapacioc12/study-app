// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> G(n + 1);
    for (int x, y; m--;) {
        cin >> x >> y;
        G[x].push_back(y);
        G[y].push_back(x);
    }
    for (auto& vecini : G) sort(vecini.begin(), vecini.end());

    vector<int> culoare(n + 1), tata(n + 1);
    for (int s = 1; s <= n; ++s) {   // câte un BFS pentru fiecare componentă
        if (culoare[s]) continue;
        queue<int> q;
        culoare[s] = 1;
        q.push(s);
        while (!q.empty()) {
            int i = q.front();
            q.pop();
            for (int j : G[i]) {
                if (!culoare[j]) {
                    culoare[j] = 3 - culoare[i];
                    tata[j] = i;
                    q.push(j);
                } else if (culoare[j] == culoare[i]) {
                    cout << "NU " << i << ' ' << j << "\nciclu";
                    // i și j sunt pe același nivel: urcăm din ambele până la strămoșul comun
                    vector<int> st{i}, dr{j};
                    while (st.back() != dr.back()) {
                        st.push_back(tata[st.back()]);
                        dr.push_back(tata[dr.back()]);
                    }
                    dr.pop_back();
                    reverse(dr.begin(), dr.end());
                    for (int x : st) cout << ' ' << x;
                    for (int x : dr) cout << ' ' << x;
                    cout << ' ' << i << '\n';
                    return 0;
                }
            }
        }
    }
    cout << "DA\n";
    for (int c : {1, 2}) {
        cout << 'V' << c << ':';
        for (int i = 1; i <= n; ++i)
            if (culoare[i] == c) cout << ' ' << i;
        cout << '\n';
    }
}
// #endregion
