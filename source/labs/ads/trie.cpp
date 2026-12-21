#include <iostream>
#include <string>
using namespace std;
struct Node { Node* next[26] = {}; bool isEnd = false; };
class Trie { Node* root = new Node();
    Node* walk(const string& s){ Node* p = root;
        for (char c : s) { p = p->next[c - 'a']; if (!p) return nullptr; } return p; }
    void collect(Node* p, string& cur){ if (p->isEnd) cout << cur << ' ';
        for (int i = 0; i < 26; i++) if (p->next[i]) { cur.push_back('a' + i); collect(p->next[i], cur); cur.pop_back(); } }
public:
    void insert(const string& s){ Node* p = root;
        for (char c : s) { int i = c - 'a'; if (!p->next[i]) p->next[i] = new Node(); p = p->next[i]; }
        p->isEnd = true; }
    bool search(const string& s){ Node* p = walk(s); return p && p->isEnd; }
    bool startsWith(const string& s){ return walk(s) != nullptr; }
    void listPrefix(string s){ Node* p = walk(s); if (p) collect(p, s); cout << '\n'; }
};
int main(){
    Trie t;
    for (string w : {"car", "card", "care", "cart", "cat", "dog", "do"}) t.insert(w);
    for (string w : {"car", "ca", "cart", "dot"}) cout << "search(" << w << ") = " << (t.search(w) ? "true" : "false") << '\n';
    cout << "startsWith(ca) = " << (t.startsWith("ca") ? "true" : "false") << '\n';
    cout << "words with prefix 'car': "; t.listPrefix("car");
}
