#include <iostream>
#include <vector>
using namespace std;
class MinHeap {
    vector<int> a;
    void up(int i){ while(i>0 && a[(i-1)/2]>a[i]){ swap(a[i],a[(i-1)/2]); i=(i-1)/2; } }
    void down(int i){
        int n=a.size();
        while(true){ int l=2*i+1,r=2*i+2,s=i;
            if(l<n && a[l]<a[s]) s=l;
            if(r<n && a[r]<a[s]) s=r;
            if(s==i) break; swap(a[i],a[s]); i=s; }
    }
public:
    void insert(int x){ a.push_back(x); up(a.size()-1); }
    int getMin(){ return a[0]; }
    int deleteMin(){ int m=a[0]; a[0]=a.back(); a.pop_back(); if(!a.empty()) down(0); return m; }
    bool empty(){ return a.empty(); }
    void print(){ for(int x:a) cout<<x<<' '; cout<<'\n'; }
};
int main(){
    MinHeap h; int v[]={35,33,42,10,14,19,27,44,26,31};
    for(int x:v) h.insert(x);
    cout<<"Heap array: "; h.print();
    cout<<"Min: "<<h.getMin()<<'\n';
    cout<<"Delete min: "<<h.deleteMin()<<"\nHeap array: "; h.print();
    cout<<"Heap sort: "; while(!h.empty()) cout<<h.deleteMin()<<' '; cout<<'\n';
}
