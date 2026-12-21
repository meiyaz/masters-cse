#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
long long comps = 0;
int partition(vector<int>& a, int lo, int hi){        // Lomuto, pivot = last element
    int pivot = a[hi], i = lo - 1;
    for (int j = lo; j < hi; j++) { comps++; if (a[j] <= pivot) swap(a[++i], a[j]); }
    swap(a[i+1], a[hi]); return i + 1;
}
void quickSort(vector<int>& a, int lo, int hi){
    if (lo < hi) { int p = partition(a, lo, hi); quickSort(a, lo, p - 1); quickSort(a, p + 1, hi); }
}
long long run(vector<int> a){ comps = 0; quickSort(a, 0, a.size() - 1); return comps; }
int main(){
    vector<int> a = {38, 27, 43, 3, 9, 82, 10};
    quickSort(a, 0, a.size() - 1);
    cout << "Sorted: "; for (int x : a) cout << x << ' '; cout << '\n';
    int n = 1000; vector<int> sorted(n), rnd(n);
    srand(42); for (int i = 0; i < n; i++) { sorted[i] = i; rnd[i] = rand() % 100000; }
    cout << "n = 1000, sorted input: " << run(sorted) << " comparisons (n(n-1)/2 = " << n*(n-1)/2 << ")\n";
    cout << "n = 1000, random input: " << run(rnd) << " comparisons (expected about 2(n+1)H(n) - 4n = 10 985)\n";
}
