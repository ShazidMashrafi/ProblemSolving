#include "debuggers/debug6.h"

#define int long long

signed main() {
    int a = 42;
    double d = 3.14;
    char c = 'A';
    bool ok = true;
    string str = "hello";

    pair<int, int> p = {5, 6};
    vector<int> v = {1, 2, 3};
    vector<bool> vb = {true, false, true};
    set<int> st = {3, 1, 2};
    map<string, int> m = {{"x", 10}, {"y", 20}};

    vector<pair<int, int>> vp = {{1, 2}, {3, 4}};
    map<string, vector<int>> mp = {{"a", {10, 20}}, {"b", {30}}};

    stack<int> stk; stk.push(1); stk.push(2); stk.push(3);
    queue<pair<int, int>> q; q.push({1, 10}); q.push({2, 20});
    priority_queue<int> pq; pq.push(5); pq.push(1); pq.push(9);

    dbg(a, d, c, ok, str, "lit");
    dbg(p);
    dbg(v, vb);
    dbg(st);
    dbg(m);
    dbg(vp);
    dbg(mp);
    dbg(stk, q, pq);
}
