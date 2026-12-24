// #region solutie
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;                                   // pe piese sunt numerele 0..n
    cin >> n;
    if (n % 2) { cout << "NU\n"; return 0; } // gradul fiecărui număr este n + 2

    vector<vector<char>> piesa(n + 1, vector<char>(n + 1, true));   // piesa[i][j]: încă nefolosită
    vector<int> stiva = {0}, sir;
    while (!stiva.empty()) {
        int v = stiva.back(), w = 0;
        while (w <= n && !piesa[v][w]) ++w;
        if (w > n) {
            sir.push_back(v);
            stiva.pop_back();
        } else {
            piesa[v][w] = piesa[w][v] = false;
            stiva.push_back(w);
        }
    }
    for (int i = 0; i + 1 < sir.size(); ++i) cout << sir[i] << '|' << sir[i + 1] << ' ';
    cout << '\n';
}
// #endregion
