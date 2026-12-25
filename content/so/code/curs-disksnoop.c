// #region solutie
#include <stdio.h>

// Citește liniile „timp tip octeți latență” și face rezumatul pe citiri și scrieri.
int main(void)
{
    double t, lat, total = 0, max = 0, prima = 0, ultima = 0;
    long b, oct[2] = {0, 0};
    int n[2] = {0, 0}, k;
    char tip;

    while ((k = scanf("%lf %c %ld %lf", &t, &tip, &b, &lat)) == 4) {
        if (tip != 'R' && tip != 'W') { fprintf(stderr, "tip necunoscut: %c\n", tip); return 1; }
        int w = tip == 'W';
        if (n[0] + n[1] == 0) prima = t;
        ultima = t;
        n[w]++;
        oct[w] += b;
        total += lat;
        if (lat > max) max = lat;
    }
    if (k != EOF || n[0] + n[1] == 0) { fprintf(stderr, "intrare gresita\n"); return 1; }
    printf("citiri: %d, %ld octeti\n", n[0], oct[0]);
    printf("scrieri: %d, %ld octeti\n", n[1], oct[1]);
    printf("latenta medie: %.2f ms, maxima: %.2f ms\n", total / (n[0] + n[1]), max);
    printf("interval: %.2f s\n", ultima - prima);
    return 0;
}
// #endregion
