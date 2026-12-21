#include <iostream>
#include <algorithm>
using namespace std;
struct Node { int key, npl; Node *left, *right;
    Node(int k) : key(k), npl(0), left(nullptr), right(nullptr) {} };
int npl(Node* t){ return t ? t->npl : -1; }
Node* merge(Node* a, Node* b){
    if (!a) return b;
    if (!b) return a;
    if (b->key < a->key) swap(a, b);          // a has the smaller root
    a->right = merge(a->right, b);            // merge along the right path
    if (npl(a->left) < npl(a->right)) swap(a->left, a->right);
    a->npl = npl(a->right) + 1;
    return a;
}
Node* insert(Node* h, int x){ return merge(h, new Node(x)); }
Node* deleteMin(Node* h, int& out){
    out = h->key; Node* r = merge(h->left, h->right); delete h; return r; }
void show(Node* t){ if (!t) return; cout << t->key << "(npl " << t->npl << ") ";
    show(t->left); show(t->right); }
int main(){
    Node *h1 = nullptr, *h2 = nullptr;
    for (int x : {3, 10, 8, 21, 14, 17, 23, 26}) h1 = insert(h1, x);
    for (int x : {6, 12, 7, 18, 24, 37, 18, 33}) h2 = insert(h2, x);
    cout << "H1 preorder: "; show(h1); cout << '\n';
    cout << "H2 preorder: "; show(h2); cout << '\n';
    Node* h = merge(h1, h2);
    cout << "Merged root = " << h->key << ", npl(root) = " << h->npl << '\n';
    cout << "deleteMin sequence: ";
    int x; while (h) { h = deleteMin(h, x); cout << x << ' '; } cout << '\n';
}
