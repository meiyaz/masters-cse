#include <iostream>
#include <queue>
#include <algorithm>
using namespace std;
struct Node { int key, h; Node *l, *r; Node(int k) : key(k), h(1), l(nullptr), r(nullptr) {} };
int h(Node* t){ return t ? t->h : 0; }
int bal(Node* t){ return h(t->l) - h(t->r); }
void upd(Node* t){ t->h = 1 + max(h(t->l), h(t->r)); }
Node* rotR(Node* y){ Node* x = y->l; y->l = x->r; x->r = y; upd(y); upd(x); return x; }
Node* rotL(Node* x){ Node* y = x->r; x->r = y->l; y->l = x; upd(x); upd(y); return y; }
Node* rebalance(Node* t){
    upd(t); int b = bal(t);
    if (b > 1)  { if (bal(t->l) < 0) { t->l = rotL(t->l); cout << "  LR at " << t->key << '\n'; }
                  else cout << "  LL at " << t->key << '\n';
                  return rotR(t); }
    if (b < -1) { if (bal(t->r) > 0) { t->r = rotR(t->r); cout << "  RL at " << t->key << '\n'; }
                  else cout << "  RR at " << t->key << '\n';
                  return rotL(t); }
    return t;
}
Node* insert(Node* t, int k){
    if (!t) return new Node(k);
    if (k < t->key) t->l = insert(t->l, k);
    else if (k > t->key) t->r = insert(t->r, k);
    else return t;
    return rebalance(t);
}
Node* remove(Node* t, int k){
    if (!t) return t;
    if (k < t->key) t->l = remove(t->l, k);
    else if (k > t->key) t->r = remove(t->r, k);
    else {
        if (!t->l || !t->r) { Node* c = t->l ? t->l : t->r; delete t; return c; }
        Node* s = t->r; while (s->l) s = s->l;     // in-order successor
        t->key = s->key; t->r = remove(t->r, s->key);
    }
    return rebalance(t);
}
void inorder(Node* t){ if (!t) return; inorder(t->l); cout << t->key << ' '; inorder(t->r); }
void levels(Node* t){
    queue<Node*> q; q.push(t);
    while (!q.empty()) { int n = q.size();
        while (n--) { Node* x = q.front(); q.pop(); cout << x->key << "[" << bal(x) << "] ";
            if (x->l) q.push(x->l); if (x->r) q.push(x->r); }
        cout << "| "; }
    cout << '\n';
}
int main(){
    Node* root = nullptr;
    for (int k : {50, 20, 60, 10, 8, 15, 32, 46, 11, 48}) { cout << "insert " << k << '\n'; root = insert(root, k); }
    cout << "In-order: "; inorder(root); cout << "\nLevel order [balance]: "; levels(root);
    cout << "delete 60\n"; root = remove(root, 60);
    cout << "Level order [balance]: "; levels(root);
}
