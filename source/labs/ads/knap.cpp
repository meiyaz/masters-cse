#include <iostream>
#include <vector>
using namespace std;
int main(){
    vector<int> w = {2, 3, 4, 5}, p = {3, 4, 5, 6};    // weights and profits
    int n = w.size(), W = 5;
    vector<vector<int>> K(n + 1, vector<int>(W + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int c = 0; c <= W; c++) {
            K[i][c] = K[i-1][c];                                       // item i not taken
            if (w[i-1] <= c) K[i][c] = max(K[i][c], K[i-1][c - w[i-1]] + p[i-1]);  // taken
        }
    cout << "DP table K[i][w]:\n";
    for (int i = 0; i <= n; i++) { for (int c = 0; c <= W; c++) cout << K[i][c] << '\t'; cout << '\n'; }
    cout << "Maximum profit = " << K[n][W] << "\nItems chosen: ";
    for (int i = n, c = W; i > 0; i--)                     // trace back
        if (K[i][c] != K[i-1][c]) { cout << "item " << i << " (w=" << w[i-1] << ", p=" << p[i-1] << ") "; c -= w[i-1]; }
    cout << '\n';
}
