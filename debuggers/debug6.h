#include <bits/stdc++.h>
using namespace std;
#define R(e) if constexpr (requires { e; })

void pr(auto x) {
    R(cerr << x) cerr << x;
    else R(x.first) {
        cerr << '('; pr(x.first);
        cerr << ", "; pr(x.second); cerr << ')';
    } else R(x.begin()) {
        cerr << '{';
        string s;
        for (auto i : x) cerr << s, pr(i), s = ", ";
        cerr << '}';
    } else R(x.pop()) { // [opt] stack, queue, pq
        cerr << '{';
        string s;
        while (!x.empty()) {
            cerr << s;
            R(x.top()) pr(x.top()); else pr(x.front());
            x.pop(); s = ", ";
        }
        cerr << '}';
    }
}
#undef R
void dbg_out() { cerr << '\n'; }
void dbg_out(auto h, auto... t) {
    pr(h);
    if (sizeof...(t)) cerr << ", ";
    dbg_out(t...);
}
#define dbg(...) cerr << __LINE__ << ": " << #__VA_ARGS__ << " = ", dbg_out(__VA_ARGS__)