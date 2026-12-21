#include <iostream>
#include <queue>
#include <vector>
using namespace std;
// B-tree of minimum degree t: every node except the root has t-1 .. 2t-1 keys.
const int T = 2;                                   // t = 2 gives a 2-3-4 tree (order 4)
struct Node { vector<int> keys; vector<Node*> kids; bool leaf = true; };
Node* root = new Node();

bool search(Node* x, int k){
    int i = 0; while (i < (int)x->keys.size() && k > x->keys[i]) i++;
    if (i < (int)x->keys.size() && x->keys[i] == k) return true;
    return x->leaf ? false : search(x->kids[i], k);
}
void splitChild(Node* x, int i){                   // x->kids[i] is full (2t-1 keys)
    Node* y = x->kids[i]; Node* z = new Node(); z->leaf = y->leaf;
    int median = y->keys[T-1];
    z->keys.assign(y->keys.begin() + T, y->keys.end());
    if (!y->leaf) { z->kids.assign(y->kids.begin() + T, y->kids.end()); y->kids.resize(T); }
    y->keys.resize(T-1);
    x->keys.insert(x->keys.begin() + i, median);   // median moves up
    x->kids.insert(x->kids.begin() + i + 1, z);
}
void insertNonFull(Node* x, int k){
    int i = x->keys.size() - 1;
    if (x->leaf) { x->keys.push_back(0);
        while (i >= 0 && k < x->keys[i]) { x->keys[i+1] = x->keys[i]; i--; }
        x->keys[i+1] = k; return; }
    while (i >= 0 && k < x->keys[i]) i--;
    i++;
    if ((int)x->kids[i]->keys.size() == 2*T-1) { splitChild(x, i); if (k > x->keys[i]) i++; }
    insertNonFull(x->kids[i], k);
}
void insert(int k){
    if ((int)root->keys.size() == 2*T-1) {         // root full: tree grows in height
        Node* s = new Node(); s->leaf = false; s->kids.push_back(root); root = s; splitChild(s, 0); }
    insertNonFull(root, k);
}
void printLevels(){
    queue<Node*> q; q.push(root);
    while (!q.empty()) { int n = q.size();
        while (n--) { Node* x = q.front(); q.pop(); cout << '[';
            for (size_t j = 0; j < x->keys.size(); j++) cout << (j ? " " : "") << x->keys[j];
            cout << "] "; for (Node* c : x->kids) q.push(c); }
        cout << '\n'; }
}
int main(){
    for (int k : {10, 20, 5, 6, 12, 30, 7, 17, 3, 4, 2, 50, 60}) insert(k);
    printLevels();
    for (int k : {6, 17, 25}) cout << "search " << k << ": " << (search(root, k) ? "found" : "not found") << '\n';
}
