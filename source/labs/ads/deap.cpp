#include <iostream>
#include <vector>
using namespace std;
// Deap stored 1-based: a[1] is the empty root; the subtree at 2 is a min-heap,
// the subtree at 3 is a max-heap. n = last used index, size = n - 1.
class Deap {
    vector<int> a{0, 0};
    int n = 1;
    static int lg(int i){ int l = 0; while (i > 1) { i >>= 1; l++; } return l; }
    bool inMin(int i){ while (i > 3) i /= 2; return i == 2; }
    int partner(int i){                      // corresponding node in the other heap
        int half = 1 << (lg(i) - 1);
        if (inMin(i)) { int j = i + half; if (j > n) j /= 2; return j; }
        return i - half;
    }
    void minUp(int i){ while (i > 2 && a[i/2] > a[i]) { swap(a[i], a[i/2]); i /= 2; } }
    void maxUp(int i){ while (i > 3 && a[i/2] < a[i]) { swap(a[i], a[i/2]); i /= 2; } }
    void place(int i, int x){                // put x into hole i and restore both heaps
        a[i] = x;
        if (n < 3) return;
        int j = partner(i);
        if (inMin(i)) { if (a[i] > a[j]) { swap(a[i], a[j]); maxUp(j); } else minUp(i); }
        else {
            // a max-heap leaf must also be >= the children of its partner
            if (2*j <= n) { j = 2*j; if (j+1 <= n && a[j+1] > a[j]) j++; }
            if (a[i] < a[j]) { swap(a[i], a[j]); minUp(j); } else maxUp(i);
        }
    }
public:
    int size(){ return n - 1; }
    void insert(int x){ n++; a.push_back(x); place(n, x); }
    int getMin(){ return a[2]; }
    int getMax(){ return n >= 3 ? a[3] : a[2]; }
    int deleteMin(){
        int m = a[2], x = a[n]; a.pop_back(); n--;
        if (n < 2) return m;
        int i = 2;                             // push the hole to a leaf of the min-heap
        while (2*i <= n) { int c = 2*i; if (c+1 <= n && a[c+1] < a[c]) c++; a[i] = a[c]; i = c; }
        if (i > n) i /= 2;
        place(i, x);
        return m;
    }
    int deleteMax(){
        if (n < 3) { int m = a[2]; a.pop_back(); n--; return m; }
        int m = a[3], x = a[n]; a.pop_back(); n--;
        if (n < 3) return m;
        int i = 3;                             // push the hole to a leaf of the max-heap
        while (2*i <= n) { int c = 2*i; if (c+1 <= n && a[c+1] > a[c]) c++; a[i] = a[c]; i = c; }
        place(i, x);
        return m;
    }
    void print(){ for (int i = 2; i <= n; i++) cout << a[i] << ' '; cout << '\n'; }
};
#ifndef TEST
int main(){
    Deap d; int v[] = {5, 45, 10, 8, 25, 40, 15, 19, 9, 30, 20};
    for (int x : v) d.insert(x);
    cout << "Deap (index 2..n): "; d.print();
    cout << "Min = " << d.getMin() << ", Max = " << d.getMax() << '\n';
    d.insert(4);  cout << "After insert 4:    "; d.print();
    cout << "deleteMin -> " << d.deleteMin() << ":   "; d.print();
    cout << "deleteMax -> " << d.deleteMax() << ":  "; d.print();
    cout << "Remaining ascending: ";
    while (d.size() > 0) cout << d.deleteMin() << ' ';
    cout << '\n';
}
#endif
