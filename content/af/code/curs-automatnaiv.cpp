// #region solutie
#include <bits/stdc++.h>
using namespace std;

// Varianta 1: automatul de potrivire construit direct din definiție, delta(q, a) = sigma(P:q a).
// Alfabetul este format din literele A..Z până la cea mai mare literă din P.
int sigma(const string &P, const string &S) {  // cel mai lung prefix al lui P care este sufix al lui S
    for (int k = min(P.size(), S.size()); k > 0; --k)
        if (S.compare(S.size() - k, k, P, 0, k) == 0) return k;
    return 0;
}

int main() {
    string P;
    cin >> P;
    int m = P.size();
    char ultima = *max_element(P.begin(), P.end());
    for (int q = 0; q <= m; ++q) {
        for (char a = 'A'; a <= ultima; ++a) cout << sigma(P, P.substr(0, q) + a) << ' ';
        cout << '\n';
    }
}
// #endregion
