#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
struct P { long long x, y; };
long long cross(P o, P a, P b){ return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x); }
long long dist2(P a, P b){ return (a.x-b.x)*(a.x-b.x) + (a.y-b.y)*(a.y-b.y); }
vector<P> graham(vector<P> pts){
    int lo = 0;                                         // lowest y, then lowest x
    for (int i = 1; i < (int)pts.size(); i++)
        if (pts[i].y < pts[lo].y || (pts[i].y == pts[lo].y && pts[i].x < pts[lo].x)) lo = i;
    swap(pts[0], pts[lo]); P p0 = pts[0];
    sort(pts.begin() + 1, pts.end(), [&](P a, P b){      // by polar angle around p0
        long long c = cross(p0, a, b); if (c != 0) return c > 0; return dist2(p0, a) < dist2(p0, b); });
    vector<P> st;
    for (P p : pts) {
        while (st.size() >= 2 && cross(st[st.size()-2], st.back(), p) <= 0) st.pop_back();  // not a left turn
        st.push_back(p);
    }
    return st;
}
int main(){
    vector<P> pts = {{0,3},{1,1},{2,2},{4,4},{0,0},{1,2},{3,1},{3,3}};
    vector<P> h = graham(pts);
    cout << "Convex hull (counter-clockwise): ";
    for (P p : h) cout << '(' << p.x << ',' << p.y << ") "; cout << '\n';
}
