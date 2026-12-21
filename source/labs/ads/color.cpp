#include <iostream>
using namespace std;
const int V = 4;
int G[V][V] = {{0,1,1,1},{1,0,1,0},{1,1,0,1},{1,0,1,0}};
int col[V], m, found = 0;
bool isSafe(int v, int c){ for (int u = 0; u < V; u++) if (G[v][u] && col[u] == c) return false; return true; }
void colour(int v){
    if (v == V) { found++; cout << "Solution " << found << ": "; for (int i = 0; i < V; i++) cout << col[i] << ' '; cout << '\n'; return; }
    for (int c = 1; c <= m; c++)
        if (isSafe(v, c)) { col[v] = c; colour(v + 1); col[v] = 0; }   // backtrack
}
int main(){
    for (m = 2; m <= 3; m++) { found = 0; cout << "m = " << m << ":\n"; colour(0);
        if (!found) cout << "  no colouring with " << m << " colours\n"; }
}
