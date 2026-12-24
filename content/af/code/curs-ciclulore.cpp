// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Construiește un ciclu hamiltonian într-un graf care respectă condiția lui Ore (sau Dirac),
// urmând demonstrația: extindem lanțul, îl închidem în ciclu, îl rupem lângă un vârf nou.
int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<bool>> a(n + 1, vector<bool>(n + 1));
    for (int x, y; m--;) {
        cin >> x >> y;
        a[x][y] = a[y][x] = true;
    }
    deque<int> lant = {1};
    vector<bool> inLant(n + 1);
    inLant[1] = true;

    while (true) {
        // 1. extindem la ambele capete cât timp se poate
        bool extins = true;
        while (extins) {
            extins = false;
            for (int v = 1; v <= n; ++v) {
                if (inLant[v]) continue;
                if (a[lant.back()][v]) lant.push_back(v);
                else if (a[lant.front()][v]) lant.push_front(v);
                else continue;
                inLant[v] = true;
                extins = true;
            }
        }
        // 2. închidem: căutăm i cu muchiile x[0]x[i+1] și x[i]x[k-1], apoi inversăm finalul
        int k = lant.size(), i = 0;
        if (!a[lant[0]][lant[k - 1]]) {
            while (i + 1 < k && !(a[lant[0]][lant[i + 1]] && a[lant[i]][lant[k - 1]])) ++i;
            if (i + 1 >= k) break;             // imposibil dacă este îndeplinită condiția
            reverse(lant.begin() + i + 1, lant.end());
        }
        if (k == n) {
            if (n < 3) break;
            for (int v : lant) cout << v << ' ';
            cout << lant[0] << '\n';
            return 0;
        }
        // 3. rotim ciclul ca să se termine într-un vârf cu vecin în afară; pasul 1 îl va adăuga
        int rotiri = 0;
        auto areVecinAfara = [&](int u) {
            for (int v = 1; v <= n; ++v)
                if (!inLant[v] && a[u][v]) return true;
            return false;
        };
        while (rotiri < k && !areVecinAfara(lant.back())) {
            lant.push_back(lant.front());
            lant.pop_front();
            ++rotiri;
        }
        if (rotiri == k) break;                // graf neconex
    }
    cout << "conditia nu este indeplinita\n";
}
// #endregion
