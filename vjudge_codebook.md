### 📖 Competitive Programming Codebook

> Auto-generated from local snippets, templates, and debuggers.
> **Tip for Lab PCs during contests:** Use `Ctrl + F` to search snippet prefixes directly.

#### 📑 Table of Contents

- **templates**
  - [cpt](#cpt)

- **debuggers**
  - [codebook_debug](#codebook_debug)

- **algorithms**
  - [binsearch](#binsearch)
  - [mo_algorithm](#mo_algorithm)
  - [ternary_search](#ternary_search)

- **data-structures**
  - [bit_trie](#bit_trie)
  - [dsu](#dsu)
  - [fenwick](#fenwick)
  - [merge_sort_tree](#merge_sort_tree)
  - [ordered_set](#ordered_set)
  - [persistent_segtree](#persistent_segtree)
  - [segtree](#segtree)
  - [segtree_lazy](#segtree_lazy)
  - [sparse_table](#sparse_table)
  - [trie](#trie)

- **dp**
  - [digit_dp](#digit_dp)
  - [lcs](#lcs)
  - [lis](#lis)
  - [sos_dp](#sos_dp)

- **geometry**
  - [closest_pair](#closest_pair)
  - [convex_hull](#convex_hull)
  - [geo_base](#geo_base)
  - [point_in_poly](#point_in_poly)
  - [polygon_area](#polygon_area)

- **graphs**
  - [01_bfs](#01_bfs)
  - [bellman_ford](#bellman_ford)
  - [bfs](#bfs)
  - [bipartite](#bipartite)
  - [bridges_articulation](#bridges_articulation)
  - [cycle_detect_dfs](#cycle_detect_dfs)
  - [dfs](#dfs)
  - [dfs_iter](#dfs_iter)
  - [dijkstra](#dijkstra)
  - [floyd_warshall](#floyd_warshall)
  - [kruskal](#kruskal)
  - [lca](#lca)
  - [multisource_bfs](#multisource_bfs)
  - [scc](#scc)
  - [topo_sort](#topo_sort)
  - [tree_depth_height](#tree_depth_height)
  - [tree_diameter](#tree_diameter)

- **maths**
  - [binpow](#binpow)
  - [combinatorics](#combinatorics)
  - [egcd_crt](#egcd_crt)
  - [matrix_exponentiation](#matrix_exponentiation)
  - [prime_check](#prime_check)
  - [sieve](#sieve)
  - [xor_basis](#xor_basis)

- **strings**
  - [kmp](#kmp)
  - [manacher](#manacher)
  - [string_hash](#string_hash)
  - [z_function](#z_function)

- **guides**
  - [STL_operations](#stl_operations)
  - [bits](#bits)
  - [general_tips](#general_tips)
  - [lambda_functions](#lambda_functions)
  - [math_reference](#math_reference)
  - [multi_testcase_guide](#multi_testcase_guide)
  - [precompile_stdcpp](#precompile_stdcpp)
  - [sublime_build](#sublime_build)

---
#### templates

##### cpt
```cpp
#include <bits/stdc++.h>
using namespace std;
#if defined(LOCAL) && !defined(ONLINE_JUDGE)
#include "debug.h"
#else
#define dbg(...)
#endif
#define  ll  long long
#define  int long long
#define  endl  '\n'
#define  ff  first
#define  ss  second
#define  pb  push_back
#define  sz(x)  (int)(x).size()
#define  all(x)  x.begin(), x.end()
#define  Dpos(n) fixed << setprecision(n)
#define  yn(f)  f? cout<<"YES\n":cout<<"NO\n"
#define  FAST  (ios_base::sync_with_stdio(false), cin.tie(nullptr));
ll binpow(ll x,ll y,ll m=LLONG_MAX) {ll ans=1;x%=m;while(y){if(y&1)ans=(ans*x)%m;x=(x*x)%m;y>>=1;}return ans;}

void solve()
{
    
}

signed main()
{
    FAST;
    // freopen("input.txt", "r", stdin);
    // freopen("output.txt", "w", stdout);

    int TCS = 1;
    // cin >> TCS;
    for (int TC = 1; TC <= TCS; ++TC)
    {
        // cout<<"Case "<<TC<<": ";
        solve();
    }
}
```

---
#### debuggers

##### codebook_debug
```cpp
#include <bits/stdc++.h>
using namespace std;

void dbg_out() { cerr << endl; }

void debug(bool x) { cerr << (x ? "true" : "false"); }
void debug(char x) { cerr << '\'' << x << '\''; }
void debug(const string &x) { cerr << '"' << x << '"'; }
void debug(const char *x) { cerr << '"' << x << '"'; }

template<size_t N>
void debug(const char (&x)[N]) { cerr << '"' << x << '"'; }

template<typename T>
requires (requires(const T &x) { cerr << x; } && !requires(const T &x) { std::begin(x); })
void debug(const T &x) { cerr << x; }

template<typename A, typename B>
void debug(const pair<A, B> &p) {
    cerr << '('; debug(p.first); cerr << ", "; debug(p.second); cerr << ')';
}

template<typename... T>
void debug(const tuple<T...> &t) {
    cerr << '(';
    int f = 0;
    apply([&f](auto... args) { ((cerr << (f++ ? ", " : ""), debug(args)), ...); }, t);
    cerr << ')';
}

template<typename T>
requires (requires(const T &x) { std::begin(x); } && !is_same_v<T, string>)
void debug(const T &x) {
    cerr << '{';
    bool f = 0;
    for (const auto &i : x) {
        if (f) cerr << ", ";
        f = 1;
        debug(i);
    }
    cerr << '}';
}

template<typename T>
requires requires(T x) { x.pop(); }
void debug(T x) {
    cerr << '{';
    bool f = 0;
    while (!x.empty()) {
        if (f) cerr << ", ";
        f = 1;
        if constexpr (requires { x.top(); }) {
            debug(x.top());
        } else {
            debug(x.front());
        }
        x.pop();
    }
    cerr << '}';
}

template<typename Head, typename... Tail>
void dbg_out(const Head &H, const Tail &... T) {
    debug(H);
    if (sizeof...(T)) cerr << ", ";
    dbg_out(T...);
}

#define dbg(...) cerr << #__VA_ARGS__ << " = ", dbg_out(__VA_ARGS__)
```

---
#### algorithms

##### binsearch
```cpp
ll lo = 0, hi = 1e18, ans = -1;

auto check = [&](ll mid) -> bool {
    return true;
};

while (lo <= hi) {
    ll mid = lo + (hi - lo) / 2;
    if (check(mid)) {
        ans = mid;
        hi = mid - 1;
    } else {
        lo = mid + 1;
    }
}
```

##### mo_algorithm
```cpp
// Mo mo; or Mo mo(max_val);  ->  mo.solve(n, qs)
struct Mo {
    int B;
    struct Query {
        int l, r, id, b;
        bool operator<(Query o) const {
            if (b != o.b) return b < o.b;
            return (b & 1) ? r < o.r : r > o.r;
        }
    };

    int cur_ans = 0;
    vector<int> freq;

    Mo(int max_val = 1e6 + 5) : freq(max_val, 0) {}

    void add(int idx) {
        // update freq and cur_ans
    }

    void remove(int idx) {
        // update freq and cur_ans
    }

    vector<int> solve(auto& queries, int n) {
        B = max(1, (int)(n / sqrt(max(1, (int)queries.size()))));
        for (auto& q : queries) q.b = q.l / B;
        sort(queries.begin(), queries.end());

        vector<int> ans(queries.size());
        int cur_l = 0, cur_r = -1;
        for (auto& q : queries) {
            while (cur_l > q.l) add(--cur_l);
            while (cur_r < q.r) add(++cur_r);
            while (cur_l < q.l) remove(cur_l++);
            while (cur_r > q.r) remove(cur_r--);
            ans[q.id] = cur_ans;
        }
        return ans;
    }
};
```

##### ternary_search
```cpp
double ternary_search_real(double l, double r, auto f) {
    for (int iter = 0; iter < 100; ++iter) {
        double m1 = l + (r - l) / 3;
        double m2 = r - (r - l) / 3;
        if (f(m1) < f(m2)) r = m2; // > for max
        else l = m1;
    }
    return l;
}

ll ternary_search_int(ll l, ll r, auto f) {
    while (r - l >= 3) {
        ll m1 = l + (r - l) / 3;
        ll m2 = r - (r - l) / 3;
        if (f(m1) < f(m2)) r = m2; // > for max
        else l = m1;
    }
    ll opt = l;
    for (ll i = l + 1; i <= r; ++i) {
        if (f(i) < f(opt)) opt = i; // > for max
    }
    return opt;
}
```

---
#### data-structures

##### bit_trie
```cpp
// BitTrie bt;  ->  bt.insert(x), bt.max_xor(x)
struct BitTrie {
    static const int BITS = 30; // 60 for ll
    struct Node {
        int next[2] = {};
        int cnt = 0;
    };
    vector<Node> t = {Node()};

    void clear() { t.assign(1, Node()); }

    void insert(int x) {
        int u = 0;
        for (int i = BITS - 1; i >= 0; --i) {
            int b = (x >> i) & 1;
            if (!t[u].next[b]) { t.emplace_back(); t[u].next[b] = t.size() - 1; }
            u = t[u].next[b];
            t[u].cnt++;
        }
    }

    bool erase(int x) {
        int u = 0;
        for (int i = BITS - 1; i >= 0; --i) {
            int b = (x >> i) & 1;
            if (!t[u].next[b] || t[t[u].next[b]].cnt == 0) return false;
            u = t[u].next[b];
        }
        u = 0;
        for (int i = BITS - 1; i >= 0; --i) {
            u = t[u].next[(x >> i) & 1];
            t[u].cnt--;
        }
        return true;
    }

    int max_xor(int x) {
        int u = 0, res = 0;
        for (int i = BITS - 1; i >= 0; --i) {
            int b = (x >> i) & 1;
            int want = 1 - b;
            if (t[u].next[want] && t[t[u].next[want]].cnt > 0) {
                res |= (1 << i);
                u = t[u].next[want];
            } else {
                u = t[u].next[b];
            }
        }
        return res;
    }

    int min_xor(int x) {
        int u = 0, res = 0;
        for (int i = BITS - 1; i >= 0; --i) {
            int b = (x >> i) & 1;
            if (t[u].next[b] && t[t[u].next[b]].cnt > 0) {
                u = t[u].next[b];
            } else {
                res |= (1 << i);
                u = t[u].next[1 - b];
            }
        }
        return res;
    }

    // Count elements v such that (x ^ v) < k
    int count_xor_lt(int x, int k) {
        int u = 0, res = 0;
        for (int i = BITS - 1; i >= 0; --i) {
            int b = (x >> i) & 1;
            int kb = (k >> i) & 1;
            if (kb) {
                if (t[u].next[b]) res += t[t[u].next[b]].cnt;
                u = t[u].next[1 - b];
            } else {
                u = t[u].next[b];
            }
            if (!u) break;
        }
        return res;
    }
};
```

##### dsu
```cpp
// DSU dsu(n); (1-indexed)
struct DSU {
    vector<int> par, siz;
    int comps;

    DSU(int n) {
        par.resize(n + 1);
        iota(par.begin(), par.end(), 0);
        siz.assign(n + 1, 1);
        comps = n;
    }

    int find(int u) {
        return par[u] == u ? u : par[u] = find(par[u]);
    }

    bool same(int u, int v) {
        return find(u) == find(v);
    }

    bool unite(int u, int v) {
        u = find(u); v = find(v);
        if (u == v) return false;
        if (siz[u] < siz[v]) swap(u, v);
        par[v] = u;
        siz[u] += siz[v];
        comps--;
        return true;
    }

    int size(int u) {
        return siz[find(u)];
    }
};
```

##### fenwick
```cpp
// BIT bit(n); (0-indexed)  ->  bit.add(i, v), bit.query(l, r)
struct BIT {
    int n;
    vector<ll> bit;

    BIT(int n = 0) : n(n), bit(n + 1, 0) {}

    void add(int i, ll v) {
        for (++i; i <= n; i += i & -i) bit[i] += v;
    }

    // sum of [0, r)
    ll pref(int r) {
        ll s = 0;
        for (; r > 0; r -= r & -r) s += bit[r];
        return s;
    }

    // sum of [l, r)
    ll query(int l, int r) { return pref(r) - pref(l); }
};
```

##### merge_sort_tree
```cpp
// MSTree mst(a); (0-indexed)
struct MSTree {
    int n;
    vector<vector<int>> tree;

    MSTree(auto& arr) {
        n = arr.size();
        tree.resize(4 * n);
        build(arr, 1, 0, n - 1);
    }

    void build(auto& arr, int p, int l, int r) {
        if (l == r) { tree[p] = {arr[l]}; return; }
        int mid = (l + r) / 2;
        build(arr, 2 * p, l, mid);
        build(arr, 2 * p + 1, mid + 1, r);
        merge(tree[2 * p].begin(), tree[2 * p].end(),
              tree[2 * p + 1].begin(), tree[2 * p + 1].end(),
              back_inserter(tree[p]));
    }

    // Count elements <= x in range [ql, qr]
    int count_le(int ql, int qr, int x, int p, int l, int r) {
        if (ql <= l && r <= qr) {
            return upper_bound(tree[p].begin(), tree[p].end(), x) - tree[p].begin();
        }
        int mid = (l + r) / 2, res = 0;
        if (ql <= mid) res += count_le(ql, qr, x, 2 * p, l, mid);
        if (qr > mid)  res += count_le(ql, qr, x, 2 * p + 1, mid + 1, r);
        return res;
    }
    int count_le(int ql, int qr, int x) { return count_le(ql, qr, x, 1, 0, n - 1); }
};
```

##### ordered_set
```cpp
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
using namespace __gnu_pbds;

typedef tree<int, null_type, less<int>, rb_tree_tag, tree_order_statistics_node_update> ordered_set;
// find_by_order(k) : returns iterator to kth smallest element (0-indexed)
// order_of_key(v)  : returns number of elements strictly smaller than v
```

##### persistent_segtree
```cpp
// PST pst(n); (0-indexed)  ->  pst.update(pos, val), pst.query(ver, l, r)
struct PST {
    struct Node {
        int l = 0, r = 0;
        int count = 0;
    };
    int n;
    vector<Node> tree;
    vector<int> roots;

    PST(int n = 0) : n(n) {
        tree.emplace_back();
        roots.push_back(0);
    }

    int update(int prev_root, int l, int r, int pos, int val) {
        int cur = tree.size();
        tree.push_back(tree[prev_root]);
        tree[cur].count += val;
        if (l == r) return cur;
        int mid = (l + r) / 2;
        if (pos <= mid)
            tree[cur].l = update(tree[prev_root].l, l, mid, pos, val);
        else
            tree[cur].r = update(tree[prev_root].r, mid + 1, r, pos, val);
        return cur;
    }
    void update(int pos, int val) {
        roots.push_back(update(roots.back(), 0, n - 1, pos, val));
    }

    int query(int node, int l, int r, int ql, int qr) {
        if (!node || ql > r || qr < l) return 0;
        if (ql <= l && r <= qr) return tree[node].count;
        int mid = (l + r) / 2;
        return query(tree[node].l, l, mid, ql, qr) + query(tree[node].r, mid + 1, r, ql, qr);
    }
    int query(int version, int ql, int qr) {
        return query(roots[version], 0, n - 1, ql, qr);
    }

    int kth(int node_l, int node_r, int l, int r, int k) {
        if (l == r) return l;
        int mid = (l + r) / 2;
        int left_count = tree[tree[node_r].l].count - tree[tree[node_l].l].count;
        if (k <= left_count)
            return kth(tree[node_l].l, tree[node_r].l, l, mid, k);
        else
            return kth(tree[node_l].r, tree[node_r].r, mid + 1, r, k - left_count);
    }
    int kth(int version_l, int version_r, int k) {
        return kth(roots[version_l], roots[version_r], 0, n - 1, k);
    }
};
```

##### segtree
```cpp
// SegTree st(a); or SegTree st(n); (0-indexed)
struct SegTree {
    struct Node {
        ll val = 0; // neutral: sum/gcd: 0, min: INF, max: -INF
        Node() {}
        Node(ll v) { // leaf value (add fields for multi-value)
            val = v;
        }
    };

    Node merge(Node a, Node b) {
        Node res;
        res.val = a.val + b.val; // min(a,b), max(a,b), gcd(a,b)
        return res;
    }

    int n;
    vector<Node> tree;

    SegTree(int n = 0) : n(n), tree(4 * n) {}
    SegTree(auto& arr) { build(arr); }

    void build(auto& arr, int p, int l, int r) {
        if (l == r) { tree[p] = Node(arr[l]); return; }
        int mid = (l + r) / 2;
        build(arr, 2 * p, l, mid);
        build(arr, 2 * p + 1, mid + 1, r);
        tree[p] = merge(tree[2 * p], tree[2 * p + 1]);
    }
    void build(auto& arr) {
        n = arr.size();
        tree.assign(4 * n, Node());
        build(arr, 1, 0, n - 1);
    }

    void update(int pos, Node val, int p, int l, int r) {
        if (l == r) { tree[p] = val; return; }
        int mid = (l + r) / 2;
        if (pos <= mid) update(pos, val, 2 * p, l, mid);
        else            update(pos, val, 2 * p + 1, mid + 1, r);
        tree[p] = merge(tree[2 * p], tree[2 * p + 1]);
    }
    void update(int pos, Node val) { update(pos, val, 1, 0, n - 1); }

    Node query(int ql, int qr, int p, int l, int r) {
        if (ql <= l && r <= qr) return tree[p];
        int mid = (l + r) / 2;
        if (qr <= mid) return query(ql, qr, 2 * p, l, mid);
        if (ql > mid)  return query(ql, qr, 2 * p + 1, mid + 1, r);
        return merge(query(ql, qr, 2 * p, l, mid), query(ql, qr, 2 * p + 1, mid + 1, r));
    }
    // inclusive [ql, qr]
    Node query(int ql, int qr) { return query(ql, qr, 1, 0, n - 1); }
};
```

##### segtree_lazy
```cpp
// LazySeg st(a); or LazySeg st(n); (0-indexed)
struct LazySeg {
    struct Node {
        ll val = 0; // neutral: sum: 0, min: INF, max: -INF
        Node() {}
        Node(ll v) { // leaf value (add fields for multi-value)
            val = v;
        }
    };

    Node merge(Node a, Node b) {
        Node res;
        res.val = a.val + b.val; // min(a,b), max(a,b)
        return res;
    }

    int n;
    vector<Node> tree;
    vector<ll> lazy;
    vector<bool> has_lazy; // handles range assign 0 cleanly

    LazySeg(int n = 0) : n(n), tree(4 * n), lazy(4 * n, 0), has_lazy(4 * n, false) {}
    LazySeg(auto& arr) { build(arr); }

    void build(auto& arr, int p, int l, int r) {
        if (l == r) { tree[p] = Node(arr[l]); return; }
        int mid = (l + r) / 2;
        build(arr, 2 * p, l, mid);
        build(arr, 2 * p + 1, mid + 1, r);
        tree[p] = merge(tree[2 * p], tree[2 * p + 1]);
    }
    void build(auto& arr) {
        n = arr.size();
        tree.assign(4 * n, Node());
        lazy.assign(4 * n, 0);
        has_lazy.assign(4 * n, false);
        build(arr, 1, 0, n - 1);
    }

    // range add (for range set: tree[p].val = val * (r - l + 1); lazy[p] = val;)
    void apply(int p, int l, int r, ll val) {
        tree[p].val += val * (r - l + 1);
        lazy[p] += val;
        has_lazy[p] = true;
    }

    void push(int p, int l, int r) {
        if (!has_lazy[p]) return;
        int mid = (l + r) / 2;
        apply(2 * p, l, mid, lazy[p]);
        apply(2 * p + 1, mid + 1, r, lazy[p]);
        lazy[p] = 0;
        has_lazy[p] = false;
    }

    void update(int ql, int qr, ll val, int p, int l, int r) {
        if (ql <= l && r <= qr) { apply(p, l, r, val); return; }
        push(p, l, r);
        int mid = (l + r) / 2;
        if (ql <= mid) update(ql, qr, val, 2 * p, l, mid);
        if (qr > mid)  update(ql, qr, val, 2 * p + 1, mid + 1, r);
        tree[p] = merge(tree[2 * p], tree[2 * p + 1]);
    }
    // inclusive [ql, qr]
    void update(int ql, int qr, ll val) { update(ql, qr, val, 1, 0, n - 1); }

    Node query(int ql, int qr, int p, int l, int r) {
        if (ql <= l && r <= qr) return tree[p];
        push(p, l, r);
        int mid = (l + r) / 2;
        if (qr <= mid) return query(ql, qr, 2 * p, l, mid);
        if (ql > mid)  return query(ql, qr, 2 * p + 1, mid + 1, r);
        return merge(query(ql, qr, 2 * p, l, mid), query(ql, qr, 2 * p + 1, mid + 1, r));
    }
    // inclusive [ql, qr]
    Node query(int ql, int qr) { return query(ql, qr, 1, 0, n - 1); }
}; 
```

##### sparse_table
```cpp
// SparseTable<ll> st(a); (0-indexed)
template <typename T>
struct SparseTable {
    int n;
    vector<vector<T>> st;

    T merge(T a, T b) {
        return min(a, b); // max(a, b), gcd(a, b), a & b
    }

    SparseTable(auto& arr) {
        n = arr.size();
        int k = __lg(n) + 1;
        st.assign(k, vector<T>(n));
        st[0] = arr;
        for (int j = 1; j < k; ++j) {
            for (int i = 0; i + (1 << j) <= n; ++i) {
                st[j][i] = merge(st[j - 1][i], st[j - 1][i + (1 << (j - 1))]);
            }
        }
    }

    T query(int l, int r) {
        int j = __lg(r - l + 1);
        return merge(st[j][l], st[j][r - (1 << j) + 1]);
    }
};
```

##### trie
```cpp
// Trie tr;  ->  tr.insert(s), tr.count(s)
struct Trie {
    struct Node {
        int next[26] = {};
        int cnt = 0, end = 0;
    };
    vector<Node> t = {Node()};

    void clear() { t.assign(1, Node()); }

    void insert(auto& s) {
        int u = 0;
        for (char c : s) {
            int b = c - 'a';
            if (!t[u].next[b]) { t.emplace_back(); t[u].next[b] = t.size() - 1; }
            u = t[u].next[b];
            t[u].cnt++;
        }
        t[u].end++;
    }

    int count(auto& s, bool exact = false) {
        int u = 0;
        for (char c : s) {
            int b = c - 'a';
            if (!t[u].next[b]) return 0;
            u = t[u].next[b];
        }
        return exact ? t[u].end : t[u].cnt;
    }

    bool erase(auto& s) {
        if (!count(s, true)) return false;
        int u = 0;
        for (char c : s) {
            u = t[u].next[c - 'a'];
            t[u].cnt--;
        }
        t[u].end--;
        return true;
    }
};
```

---
#### dp

##### digit_dp
```cpp
// digit_dp(s, d): count in [0, s] with digit sum % d == 0
ll digit_dp(string s, int d) {
    int n = s.size();
    vector<vector<ll>> memo(n, vector<ll>(d, -1));
    auto dfs = [&](auto& self, int pos, int rem, bool tight) {
        if (pos == n) return (ll)(rem == 0);
        if (!tight && memo[pos][rem] != -1) return memo[pos][rem];
        int lim = tight ? s[pos] - '0' : 9;
        ll ans = 0;
        for (int x = 0; x <= lim; ++x) {
            ans += self(self, pos + 1, (rem + x) % d,
                        tight && x == lim);
        }
        if (!tight) memo[pos][rem] = ans;
        return ans;
    };
    return dfs(dfs, 0, 0, true);
}
```

##### lcs
```cpp
// LCS lcs(s, t);  ->  lcs.len, lcs.ans
struct LCS {
    string ans;
    int len = 0;

    LCS(auto& s, auto& t) {
        int n = s.size(), m = t.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < m; ++j) {
                if (s[i] == t[j]) dp[i + 1][j + 1] = dp[i][j] + 1;
                else dp[i + 1][j + 1] = max(dp[i][j + 1], dp[i + 1][j]);
            }
        }

        int i = n, j = m;
        while (i > 0 && j > 0) {
            if (s[i - 1] == t[j - 1]) {
                ans += s[i - 1];
                --i; --j;
            } else if (dp[i - 1][j] > dp[i][j - 1]) {
                --i;
            } else {
                --j;
            }
        }
        reverse(ans.begin(), ans.end());
        len = ans.size();
    }
};
```

##### lis
```cpp
// LIS lis(a);  ->  lis.len, lis.idx
struct LIS {
    vector<int> idx;
    int len = 0;

    LIS(auto& a) {
        int n = a.size();
        vector<int> tail, t_idx, par(n, -1);
        for (int i = 0; i < n; ++i) {
            int p = lower_bound(tail.begin(), tail.end(), a[i]) - tail.begin(); // upper_bound for non-decreasing
            if (p == (int)tail.size()) {
                tail.push_back(a[i]);
                t_idx.push_back(i);
            } else {
                tail[p] = a[i];
                t_idx[p] = i;
            }
            if (p > 0) par[i] = t_idx[p - 1];
        }

        for (int c = t_idx.empty() ? -1 : t_idx.back(); c != -1; c = par[c])
            idx.push_back(c);
        reverse(idx.begin(), idx.end());
        len = idx.size();
    }
};
```

##### sos_dp
```cpp
// SOS DP: F[mask] = sum of f[sub] for sub <= mask, O(n*2^n)
void sos_dp(int n, auto& f) {
    for (int b = 0; b < n; ++b) {
        for (int mask = 0; mask < (1 << n); ++mask) {
            if (mask & (1 << b)) f[mask] += f[mask ^ (1 << b)];
            // superset: if (!(mask & (1<<b))) f[mask]+=f[mask|(1<<b)];
        }
    }
}
```

---
#### geometry

##### closest_pair
```cpp
// closest_pair(p) -> min squared dist, O(n log n) (vector<Point>)
ll closest_pair(auto p) {
    sort(p.begin(), p.end(), [](auto a, auto b) {
        return a.x == b.x ? a.y < b.y : a.x < b.x;
    });
    set<pair<ll, ll>> s;
    ll best = LLONG_MAX;
    for (int i = 0, j = 0; i < (int)p.size(); ++i) {
        ll d = ceill(sqrtl(best));
        while (j < i && p[i].x - p[j].x > d) {
            s.erase({p[j].y, p[j].x});
            j++;
        }
        for (auto it = s.lower_bound({p[i].y - d, LLONG_MIN});
             it != s.end() && it->first <= p[i].y + d; ++it) {
            ll dy = it->first - p[i].y, dx = it->second - p[i].x;
            best = min(best, dx * dx + dy * dy);
        }
        s.insert({p[i].y, p[i].x});
    }
    return best;
}
```

##### convex_hull
```cpp
struct Point {
    ll x, y;
    bool operator<(Point o) const { return x == o.x ? y < o.y : x < o.x; }
    bool operator==(Point o) const { return x == o.x && y == o.y; }
};

ll cross(Point a, Point b, Point c) {
    return (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x);
}

// Hull ch(pts);  ->  ch.h  (pts: vector<Point>)
struct Hull {
    vector<Point> h;

    Hull(auto pts) { // Monotone Chain
        int n = pts.size(), k = 0;
        if (n <= 2) { h = pts; return; }
        h.resize(2 * n);
        sort(pts.begin(), pts.end());
        pts.erase(unique(pts.begin(), pts.end()), pts.end());
        n = pts.size();

        for (int i = 0; i < n; ++i) {
            while (k >= 2 && cross(h[k - 2], h[k - 1], pts[i]) <= 0) k--;
            h[k++] = pts[i];
        }
        for (int i = n - 2, t = k + 1; i >= 0; --i) {
            while (k >= t && cross(h[k - 2], h[k - 1], pts[i]) <= 0) k--;
            h[k++] = pts[i];
        }
        h.resize(k - 1);
    }
};
```

##### geo_base
```cpp
// cross(a,b,c): >0 LEFT, <0 RIGHT, 0 collinear; seg_hit(a,b,c,d)
struct Point {
    ll x, y;
};

ll cross(Point a, Point b, Point c) {
    return (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x);
}

int sgn(ll v) { return (v > 0) - (v < 0); }

bool on_seg(Point a, Point b, Point p) {
    return !cross(a, b, p)
        && min(a.x, b.x) <= p.x && p.x <= max(a.x, b.x)
        && min(a.y, b.y) <= p.y && p.y <= max(a.y, b.y);
}

bool seg_hit(Point a, Point b, Point c, Point d) {
    if (sgn(cross(a, b, c)) * sgn(cross(a, b, d)) < 0 &&
        sgn(cross(c, d, a)) * sgn(cross(c, d, b)) < 0) return true;
    return on_seg(a, b, c) || on_seg(a, b, d)
        || on_seg(c, d, a) || on_seg(c, d, b);
}
```

##### point_in_poly
```cpp
// requires geo_base (Point, cross, on_seg)
// point_in_poly(p, q) -> 1: INSIDE, 0: BOUNDARY, -1: OUTSIDE (O(n))
int point_in_poly(auto& p, Point q) {
    int n = p.size();
    bool in = false;
    for (int i = 0; i < n; ++i) {
        Point a = p[i], b = p[(i + 1) % n];
        if (on_seg(a, b, q)) return 0;
        if ((a.y > q.y) != (b.y > q.y)
            && (cross(a, b, q) > 0) == (b.y > a.y)) {
            in ^= 1;
        }
    }
    return in ? 1 : -1;
}
```

##### polygon_area
```cpp
// vector<Point> p;  ->  poly_area2(p)
struct Point {
    ll x, y;
};

// 2 * Area (exact integer, / 2.0 for double)
ll poly_area2(auto& p) {
    ll area = 0;
    int n = p.size();
    for (int i = 0; i < n; ++i) {
        int j = (i + 1) % n;
        area += p[i].x * p[j].y - p[j].x * p[i].y;
    }
    return abs(area);
}
```

---
#### graphs

##### 01_bfs
```cpp
// BFS01 b(n, src, g); (1-indexed, g[u] = {{v, w}})
struct BFS01 {
    int INF = 1e9 + 10;
    vector<int> dist, par;

    BFS01(int n, int src, auto& g) : dist(n + 1, INF), par(n + 1, -1) {
        deque<int> dq;
        dist[src] = 0;
        dq.push_back(src);
        while (!dq.empty()) {
            int u = dq.front(); dq.pop_front();
            for (auto [v, w] : g[u]) {
                if (dist[u] + w < dist[v]) {
                    dist[v] = dist[u] + w;
                    par[v] = u;
                    if (w == 0) dq.push_front(v);
                    else dq.push_back(v);
                }
            }
        }
    }

    vector<int> get_path(int target) {
        if (dist[target] >= INF) return {};
        vector<int> path;
        for (int v = target; v != -1; v = par[v]) path.push_back(v);
        reverse(path.begin(), path.end());
        return path;
    }
};
```

##### bellman_ford
```cpp
struct Edge {
    int u, v;
    ll w;
};

// Bellman bf(n, src, edges); (1-indexed, edges: vector<Edge>)
struct Bellman {
    ll INF = 1e18;
    vector<ll> dist;
    bool neg_cycle = false;

    Bellman(int n, int src, auto& edges) : dist(n + 1, INF) {
        dist[src] = 0;
        for (int i = 1; i <= n - 1; ++i) {
            for (auto [u, v, w] : edges) {
                if (dist[u] < INF && dist[u] + w < dist[v]) {
                    dist[v] = dist[u] + w;
                }
            }
        }

        for (auto [u, v, w] : edges) {
            if (dist[u] < INF && dist[u] + w < dist[v]) {
                neg_cycle = true;
                break;
            }
        }
    }
};
```

##### bfs
```cpp
// BFS b(n, src, g); (1-indexed)
struct BFS {
    vector<int> dist, par;

    BFS(int n, int src, auto& g) : dist(n + 1, -1), par(n + 1, -1) {
        queue<int> q;
        dist[src] = 0;
        q.push(src);
        while (!q.empty()) {
            int u = q.front(); q.pop();
            for (int v : g[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    par[v] = u;
                    q.push(v);
                }
            }
        }
    }

    vector<int> get_path(int target) {
        if (dist[target] == -1) return {};
        vector<int> path;
        for (int v = target; v != -1; v = par[v]) path.push_back(v);
        reverse(path.begin(), path.end());
        return path;
    }
};
```

##### bipartite
```cpp
// Bipartite bp(n, g); (1-indexed)  ->  bp.ok, bp.color
struct Bipartite {
    vector<int> color; // 0 or 1, -1: unvisited
    bool ok = true;

    Bipartite(int n, auto& g) : color(n + 1, -1) {
        auto dfs = [&](auto& self, int u, int c) -> bool {
            color[u] = c;
            for (int v : g[u]) {
                if (color[v] == -1) {
                    if (!self(self, v, c ^ 1)) return false;
                } else if (color[v] == color[u]) {
                    return false;
                }
            }
            return true;
        };

        for (int i = 1; i <= n; ++i) {
            if (color[i] == -1 && !dfs(dfs, i, 0)) {
                ok = false;
                break;
            }
        }
    }
};
```

##### bridges_articulation
```cpp
// Bridges br(n, g); (1-indexed)  ->  br.bridges, br.cut
struct Bridges {
    int timer = 0;
    vector<int> tin, low;
    vector<bool> cut;
    vector<pair<int, int>> bridges;

    Bridges(int n, auto& g) : tin(n + 1, 0), low(n + 1, 0), cut(n + 1, false) {
        auto dfs = [&](auto& self, int u, int p) -> void {
            tin[u] = low[u] = ++timer;
            int children = 0;

            for (int v : g[u]) {
                if (v == p) continue; // for multigraph: skip edge_id instead of p
                if (tin[v]) {
                    low[u] = min(low[u], tin[v]);
                } else {
                    self(self, v, u);
                    low[u] = min(low[u], low[v]);
                    if (low[v] > tin[u]) bridges.push_back({u, v});
                    if (low[v] >= tin[u] && p != 0) cut[u] = true;
                    children++;
                }
            }
            if (p == 0 && children > 1) cut[u] = true;
        };

        for (int i = 1; i <= n; ++i) {
            if (!tin[i]) dfs(dfs, i, 0);
        }
    }
};
```

##### cycle_detect_dfs
```cpp
// Cycle cyc(n, g); (1-indexed, directed)  ->  cyc.has_cyc, cyc.cycle
struct Cycle {
    vector<int> vis; // 0: unvisited, 1: on stack, 2: done
    vector<int> cycle;
    bool has_cyc = false;

    Cycle(int n, auto& g) : vis(n + 1, 0) {
        vector<int> par(n + 1, -1);
        auto dfs = [&](auto& self, int u) -> bool {
            vis[u] = 1;
            for (int v : g[u]) {
                if (vis[v] == 1) {
                    cycle.push_back(v);
                    for (int cur = u; cur != v; cur = par[cur]) cycle.push_back(cur);
                    cycle.push_back(v);
                    reverse(cycle.begin(), cycle.end());
                    return true;
                }
                if (!vis[v]) {
                    par[v] = u;
                    if (self(self, v)) return true;
                }
            }
            vis[u] = 2;
            return false;
        };

        for (int i = 1; i <= n; ++i) {
            if (!vis[i] && dfs(dfs, i)) {
                has_cyc = true;
                break;
            }
        }
    }
};
```

##### dfs
```cpp
// lambda DFS
auto dfs = [&](auto& self, int u, int p) -> void {
    for (int v : g[u]) {
        if (v == p) continue;
        self(self, v, u);
    }
};
dfs(dfs, 1, 0);
```

##### dfs_iter
```cpp
// (1-indexed)
vector<bool> vis(n + 1, false);
vector<int> st = {1}; // backtrack: st = {{1, 0}};
while (!st.empty()) {
    int u = st.back(); // auto [u, state];
    st.pop_back();
    // if (state == 1) { /* on exit */ continue; }
    if (vis[u]) continue;
    vis[u] = true;
    // st.push_back({u, 1}); // push exit
    for (int v : g[u]) {
        if (!vis[v]) st.push_back(v); // st.push_back({v, 0});
    }
}
```

##### dijkstra
```cpp
// Dijkstra dj(n, src, g); (1-indexed, g[u] = {{v, w}})
struct Dijkstra {
    ll INF = 1e18;
    vector<ll> dist;
    vector<int> par;

    Dijkstra(int n, int src, auto& g) : dist(n + 1, INF), par(n + 1, -1) {
        priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> pq;
        dist[src] = 0;
        pq.push({0, src});

        while (!pq.empty()) {
            auto [d, u] = pq.top();
            pq.pop();
            if (d > dist[u]) continue;

            for (auto [v, w] : g[u]) {
                if (dist[u] + w < dist[v]) {
                    dist[v] = dist[u] + w;
                    par[v] = u;
                    pq.push({dist[v], v});
                }
            }
        }
    }

    vector<int> get_path(int target) {
        if (dist[target] == INF) return {};
        vector<int> path;
        for (int v = target; v != -1; v = par[v]) path.push_back(v);
        reverse(path.begin(), path.end());
        return path;
    }
};
```

##### floyd_warshall
```cpp
// Floyd fw(n, adj_mat); (1-indexed, INF = 1e18)
struct Floyd {
    ll INF = 1e18;
    int n;
    vector<vector<ll>> dist;
    bool neg_cycle = false;

    Floyd(int _n, auto& adj_mat) : n(_n), dist(adj_mat) {
        for (int k = 1; k <= n; ++k) {
            for (int i = 1; i <= n; ++i) {
                for (int j = 1; j <= n; ++j) {
                    if (dist[i][k] < INF && dist[k][j] < INF)
                        dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
                }
            }
        }

        for (int i = 1; i <= n; ++i) {
            if (dist[i][i] < 0) neg_cycle = true;
        }
    }
};
```

##### kruskal
```cpp
// requires DSU
struct Edge {
    int u, v;
    ll w;
    bool operator<(Edge o) const { return w < o.w; }
};

// Kruskal kr(n, edges); (1-indexed, edges: vector<Edge>)  ->  kr.cost, kr.mst
struct Kruskal {
    ll cost = 0;
    vector<Edge> mst;

    Kruskal(int n, auto& edges) {
        sort(edges.begin(), edges.end());
        DSU dsu(n);
        for (auto& e : edges) {
            if (dsu.unite(e.u, e.v)) {
                cost += e.w;
                mst.push_back(e);
            }
        }
    }
};
```

##### lca
```cpp
// LCA lca(n, root, g); (1-indexed)
struct LCA {
    int n, LOGN;
    vector<int> depth;
    vector<vector<int>> up;

    LCA(int _n, int root, auto& g) : n(_n), depth(n + 1, 0) {
        LOGN = __lg(n) + 2;
        up.assign(n + 1, vector<int>(LOGN, 0));

        auto dfs = [&](auto& self, int u, int p, int d) -> void {
            depth[u] = d;
            up[u][0] = p;
            for (int j = 1; j < LOGN; ++j) {
                up[u][j] = up[up[u][j - 1]][j - 1];
            }
            for (int v : g[u]) {
                if (v != p) self(self, v, u, d + 1);
            }
        };
        dfs(dfs, root, 0, 1);
    }

    int get_lca(int u, int v) {
        if (depth[u] < depth[v]) swap(u, v);
        for (int j = LOGN - 1; j >= 0; --j) {
            if (depth[u] - (1 << j) >= depth[v]) u = up[u][j];
        }
        if (u == v) return u;
        for (int j = LOGN - 1; j >= 0; --j) {
            if (up[u][j] != up[v][j]) {
                u = up[u][j];
                v = up[v][j];
            }
        }
        return up[u][0];
    }

    int get_dist(int u, int v) {
        return depth[u] + depth[v] - 2 * depth[get_lca(u, v)];
    }

    int kth_ancestor(int u, int k) {
        for (int j = 0; j < LOGN; ++j) {
            if (k & (1 << j)) u = up[u][j];
        }
        return u;
    }
};
```

##### multisource_bfs
```cpp
// MSBFS mb(n, m, src); (0-indexed grid, src: vector<pair<int,int>>)
struct MSBFS {
    int n, m;
    vector<vector<int>> dist;
    int dx[4] = {0, 0, 1, -1};
    int dy[4] = {1, -1, 0, 0};

    MSBFS(int _n, int _m, auto& src)
        : n(_n), m(_m), dist(n, vector<int>(m, -1)) {
        queue<pair<int, int>> q;
        for (auto [x, y] : src) {
            dist[x][y] = 0;
            q.push({x, y});
        }

        while (!q.empty()) {
            auto [x, y] = q.front();
            q.pop();

            for (int i = 0; i < 4; ++i) { // change to 8 for 8-dir
                int nx = x + dx[i], ny = y + dy[i];
                if (nx >= 0 && nx < n && ny >= 0 && ny < m && dist[nx][ny] == -1) {
                    dist[nx][ny] = dist[x][y] + 1;
                    q.push({nx, ny});
                }
            }
        }
    }
};
```

##### scc
```cpp
// SCC scc(n, g); (1-indexed)  ->  scc.comp, scc.sccs
struct SCC {
    int n, timer = 0, scc_cnt = 0;
    vector<int> tin, low, comp, st;
    vector<bool> in_stack;
    vector<vector<int>> sccs;

    SCC(int _n, auto& g)
        : n(_n), tin(n + 1, 0), low(n + 1, 0), comp(n + 1, 0), in_stack(n + 1, false) {
        auto dfs = [&](auto& self, int u) -> void {
            tin[u] = low[u] = ++timer;
            st.push_back(u);
            in_stack[u] = true;

            for (int v : g[u]) {
                if (!tin[v]) {
                    self(self, v);
                    low[u] = min(low[u], low[v]);
                } else if (in_stack[v]) {
                    low[u] = min(low[u], tin[v]);
                }
            }

            if (low[u] == tin[u]) {
                sccs.push_back({});
                scc_cnt++;
                while (true) {
                    int v = st.back();
                    st.pop_back();
                    in_stack[v] = false;
                    comp[v] = scc_cnt;
                    sccs.back().push_back(v);
                    if (u == v) break;
                }
            }
        };

        for (int i = 1; i <= n; ++i) {
            if (!tin[i]) dfs(dfs, i);
        }
    }
};
```

##### topo_sort
```cpp
// Topo tp(n, g); (1-indexed)  ->  tp.dag, tp.order
struct Topo {
    vector<int> order;
    bool dag = true;

    Topo(int n, auto& g) {
        vector<int> in(n + 1, 0);
        for (int u = 1; u <= n; ++u) {
            for (int v : g[u]) in[v]++;
        }

        queue<int> q;
        for (int i = 1; i <= n; ++i) {
            if (in[i] == 0) q.push(i);
        }

        while (!q.empty()) {
            int u = q.front();
            q.pop();
            order.push_back(u);

            for (int v : g[u]) {
                if (--in[v] == 0) q.push(v);
            }
        }

        if ((int)order.size() < n) dag = false;
    }
};
```

##### tree_depth_height
```cpp
// Tree tr(n, root, g); (1-indexed)  ->  tr.dep, tr.h, tr.sz, tr.par
struct Tree {
    vector<int> dep, h, sz, par;

    Tree(int n, int root, auto& g)
        : dep(n + 1, 0), h(n + 1, 0), sz(n + 1, 1), par(n + 1, 0) {
        auto dfs = [&](auto& self, int u, int p) -> void {
            par[u] = p;
            dep[u] = dep[p] + 1;
            for (int v : g[u]) {
                if (v == p) continue;
                self(self, v, u);
                h[u] = max(h[u], h[v] + 1);
                sz[u] += sz[v];
            }
        };
        dfs(dfs, root, 0);
    }
};
```

##### tree_diameter
```cpp
// TreeDia td(n, g); (1-indexed)  ->  td.dia, td.u, td.v
struct TreeDia {
    int dia = 0, u = 1, v = 1;

    TreeDia(int n, auto& g) {
        auto bfs = [&](int src) {
            vector<int> dist(n + 1, -1);
            queue<int> q;
            dist[src] = 0;
            q.push(src);
            int far = src;

            while (!q.empty()) {
                int x = q.front();
                q.pop();
                if (dist[x] > dist[far]) far = x;

                for (int y : g[x]) {
                    if (dist[y] == -1) {
                        dist[y] = dist[x] + 1;
                        q.push(y);
                    }
                }
            }
            return pair{far, dist[far]};
        };

        u = bfs(1).first;
        auto res = bfs(u);
        v = res.first;
        dia = res.second;
    }
};
```

---
#### maths

##### binpow
```cpp
// for mod > 2e9: (__int128)res * a % mod
ll binpow(ll a, ll b, ll mod = 1e9 + 7) {
    ll res = 1;
    a %= mod;
    while (b > 0) {
        if (b & 1) res = res * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}

ll inv(ll a, ll m = 1e9 + 7) {
    return binpow(a, m - 2, m);
}
```

##### combinatorics
```cpp
// Comb C; or Comb C(n, mod); (requires binpow)
struct Comb {
    int n, mod;
    vector<ll> fact, inv;

    Comb(int n = 1e6 + 5, int mod = 1e9 + 7) : n(n), mod(mod), fact(n), inv(n) {
        fact[0] = inv[0] = 1;
        for (int i = 1; i < n; ++i) fact[i] = fact[i - 1] * i % mod;
        inv[n - 1] = binpow(fact[n - 1], mod - 2, mod);
        for (int i = n - 2; i >= 1; --i) inv[i] = inv[i + 1] * (i + 1) % mod;
    }

    ll nCr(int n, int r) {
        if (r < 0 || r > n) return 0;
        return fact[n] * inv[r] % mod * inv[n - r] % mod;
    }

    ll nPr(int n, int r) {
        if (r < 0 || r > n) return 0;
        return fact[n] * inv[n - r] % mod;
    }
};
```

##### egcd_crt
```cpp
// egcd, inv_mod (any mod), dioph (ax+by=c), crt_merge
ll egcd(ll a, ll b, ll &x, ll &y) {
    if (b == 0) { x = 1; y = 0; return a; }
    ll x1, y1, g = egcd(b, a % b, x1, y1);
    x = y1;
    y = x1 - (a / b) * y1;
    return g;
}

ll norm_mod(ll a, ll m) { a %= m; return a < 0 ? a + m : a; }

ll inv_mod(ll a, ll m) { // m > 1, -1 if gcd != 1
    ll x, y, g = egcd(norm_mod(a, m), m, x, y);
    return g == 1 ? norm_mod(x, m) : -1;
}

bool dioph(ll a, ll b, ll c, ll &x, ll &y) {
    ll g = egcd(abs(a), abs(b), x, y);
    if (c % g) return false;
    x *= c / g; y *= c / g;
    if (a < 0) x = -x;
    if (b < 0) y = -y;
    return true;
}

// merge x = r (mod m) with x = a (mod n); lcm must fit ll
bool crt_merge(ll &r, ll &m, ll a, ll n) {
    ll x, y, g = egcd(m, n, x, y);
    __int128 d = (__int128)a - r;
    if (d % g) return false;
    ll n2 = n / g, t = 0;
    if (n2 > 1) t = norm_mod((ll)(d / g * x % n2), n2);
    __int128 mod = (__int128)m * n2;
    __int128 nr = ((__int128)r + (__int128)m * t) % mod;
    if (nr < 0) nr += mod;
    r = (ll)nr; m = (ll)mod;
    return true;
}
```

##### matrix_exponentiation
```cpp
// Mat M(n);  ->  M.pow(exp, mod)
struct Mat {
    int n;
    vector<vector<ll>> a;

    Mat(int n) : n(n), a(n, vector<ll>(n, 0)) {}

    static Mat id(int n) {
        Mat res(n);
        for (int i = 0; i < n; ++i) res.a[i][i] = 1;
        return res;
    }

    Mat mul(auto& o, ll m = 1e9 + 7) {
        Mat res(n);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                for (int k = 0; k < n; ++k) {
                    res.a[i][j] = (res.a[i][j] + a[i][k] * o.a[k][j]) % m;
                }
            }
        }
        return res;
    }

    Mat pow(ll p, ll m = 1e9 + 7) {
        Mat res = Mat::id(n), base = *this;
        while (p > 0) {
            if (p & 1) res = res.mul(base, m);
            base = base.mul(base, m);
            p >>= 1;
        }
        return res;
    }
};
```

##### prime_check
```cpp
bool prime_check(ll n) {
    if (n < 2) return false;
    if (n == 2 || n == 3) return true;
    if (n % 2 == 0 || n % 3 == 0) return false;
    for (ll i = 5; i * i <= n; i += 6) {
        if (n % i == 0 || n % (i + 2) == 0) return false;
    }
    return true;
}
```

##### sieve
```cpp
// Sieve sv; or Sieve sv(n);  ->  sv.primes, sv.spf, sv.factors(x)
struct Sieve {
    vector<int> spf, primes;

    Sieve(int n = 1e7 + 10) : spf(n, 0) {
        for (int i = 2; i < n; ++i) {
            if (!spf[i]) {
                spf[i] = i;
                primes.push_back(i);
            }
            for (int p : primes) {
                if (p > spf[i] || 1LL * i * p >= n) break;
                spf[i * p] = p;
            }
        }
    }

    vector<int> factors(int x) {
        vector<int> res;
        while (x > 1) {
            res.push_back(spf[x]);
            x /= spf[x];
        }
        return res;
    }
};
```

##### xor_basis
```cpp
// XorBasis xb; -> xb.add(x), xb.max_xor(), xb.can_make(x)
struct XorBasis {
    static const int B = 60; // 63 for full uint64_t
    unsigned long long p[B + 1] = {};

    bool add(unsigned long long x) {
        for (int i = B; i >= 0; --i) {
            if (!(x >> i & 1ULL)) continue;
            if (!p[i]) { p[i] = x; return true; }
            x ^= p[i];
        }
        return false; // linearly dependent
    }

    unsigned long long max_xor(unsigned long long x = 0) {
        for (int i = B; i >= 0; --i) x = max(x, x ^ p[i]);
        return x;
    }

    bool can_make(unsigned long long x) {
        for (int i = B; i >= 0; --i) {
            if (!(x >> i & 1ULL)) continue;
            if (!p[i]) return false;
            x ^= p[i];
        }
        return true;
    }
};
```

---
#### strings

##### kmp
```cpp
// pi[i] = longest proper prefix == suffix of s[0..i], O(n)
vector<int> kmp(auto& s) {
    int n = s.size();
    vector<int> pi(n, 0);
    for (int i = 1; i < n; ++i) {
        int j = pi[i - 1];
        while (j && s[i] != s[j]) j = pi[j - 1];
        if (s[i] == s[j]) ++j;
        pi[i] = j;
    }
    return pi;
}
```

##### manacher
```cpp
// Manacher man(s);
struct Manacher {
    int n;
    string ms;
    vector<int> p;

    Manacher(auto& s) {
        ms = "^#";
        for (char c : s) { ms += c; ms += '#'; }
        ms += '$';
        n = ms.size();
        p.assign(n, 0);
        int l = 1, r = 1;
        for (int i = 1; i < n - 1; i++) {
            p[i] = max(0, min(r - i, p[l + (r - i)]));
            while (ms[i - p[i]] == ms[i + p[i]]) p[i]++;
            if (i + p[i] > r) { l = i - p[i]; r = i + p[i]; }
        }
    }

    // 0-indexed [l, r]
    bool is_pal(int l, int r) {
        return p[l + r + 2] - 1 >= r - l + 1;
    }

    // returns {start_idx, len}
    pair<int, int> longest() {
        int mx = 0, center = 0;
        for (int i = 1; i < n - 1; i++) {
            if (p[i] > mx) { mx = p[i]; center = i; }
        }
        int len = mx - 1;
        return {(center - len) / 2, len};
    }
};
```

##### string_hash
```cpp
const int MOD1 = 127657753, MOD2 = 987654319;
const int base1 = 137, base2 = 277;
const int MAXN = 1e6 + 9;
vector<pair<int, int>> pw(MAXN), inv_pw(MAXN);

// requires binpow(base, exp, mod)
void precal_pow() {
    if (pw[0].first != 0) return;
    pw[0] = inv_pw[0] = {1, 1};
    int inv_b1 = binpow(base1, MOD1 - 2, MOD1);
    int inv_b2 = binpow(base2, MOD2 - 2, MOD2);
    for (int i = 1; i < MAXN; i++) {
        pw[i].first = (1LL * pw[i - 1].first * base1) % MOD1;
        pw[i].second = (1LL * pw[i - 1].second * base2) % MOD2;
        inv_pw[i].first = (1LL * inv_pw[i - 1].first * inv_b1) % MOD1;
        inv_pw[i].second = (1LL * inv_pw[i - 1].second * inv_b2) % MOD2;
    }
}

// Hashing h(s);  ->  h.get(l, r), h.is_pal(l, r) (1-indexed)
struct Hashing {
    int n;
    string s;
    vector<pair<int, int>> hs, rhs;

    Hashing(auto& _s) {
        precal_pow();
        s = _s;
        n = s.size();
        hs.assign(n + 1, {0, 0});
        rhs.assign(n + 1, {0, 0});
        for (int i = 0; i < n; i++) {
            hs[i + 1].first = (hs[i].first + 1LL * pw[i].first * s[i]) % MOD1;
            hs[i + 1].second = (hs[i].second + 1LL * pw[i].second * s[i]) % MOD2;
            rhs[i + 1].first = (rhs[i].first + 1LL * pw[i].first * s[n - 1 - i]) % MOD1;
            rhs[i + 1].second = (rhs[i].second + 1LL * pw[i].second * s[n - 1 - i]) % MOD2;
        }
    }

    pair<int, int> get(int l, int r) { // 1-indexed [l, r]
        pair<int, int> ans;
        ans.first = (1LL * (hs[r].first - hs[l - 1].first + MOD1) * inv_pw[l - 1].first) % MOD1;
        ans.second = (1LL * (hs[r].second - hs[l - 1].second + MOD2) * inv_pw[l - 1].second) % MOD2;
        return ans;
    }

    pair<int, int> get_rev(int l, int r) { // 1-indexed [l, r]
        int rev_l = n - r + 1, rev_r = n - l + 1;
        pair<int, int> ans;
        ans.first = (1LL * (rhs[rev_r].first - rhs[rev_l - 1].first + MOD1) * inv_pw[rev_l - 1].first) % MOD1;
        ans.second = (1LL * (rhs[rev_r].second - rhs[rev_l - 1].second + MOD2) * inv_pw[rev_l - 1].second) % MOD2;
        return ans;
    }

    pair<int, int> get() { return get(1, n); }
    bool is_pal(int l, int r) { return get(l, r) == get_rev(l, r); }
};
```

##### z_function
```cpp
vector<int> z_func(auto& s) {
    int n = s.size();
    vector<int> z(n);
    for (int i = 1, l = 0, r = 0; i < n; i++) {
        if (i <= r) z[i] = min(z[i - l], r - i + 1);
        while (i + z[i] < n && s[z[i]] == s[i + z[i]]) ++z[i];
        if (i + z[i] - 1 > r) { l = i; r = i + z[i] - 1; }
    }
    return z;
}
```

---
#### guides

##### STL_operations
```cpp
// ================================================================
// STL COMPLEXITY & CHEATSHEET
// Rule: Any operation NOT listed below is O(1) (e.g. push_back,
// pop_back, front, back, size, empty, operator[] on vector/deque).
// ================================================================

// --- VECTOR / DEQUE / LIST ---
v.clear()                         // O(N)
v.erase(iter), v.insert(iter, x)  // O(N) - shifts subsequent elements
v.erase(start_iter, end_iter)     // O(N)

// --- PRIORITY QUEUE ---
priority_queue<int> pq;                                    // Max-heap
priority_queue<int, vector<int>, greater<int>> pq;         // Min-heap
// Custom comparator (sort by second ascending):
struct Cmp { bool operator()(const pair<int,int>& a, const pair<int,int>& b) { return a.second > b.second; } };
priority_queue<pair<int,int>, vector<pair<int,int>>, Cmp> pq;
pq.push(x), pq.pop()              // O(log N)

// --- SET / MULTISET / MAP (Red-Black Tree) ---
// insert, erase, find, count, lower_bound, upper_bound: all O(log N)
s.clear(), m.clear()              // O(N)
// TRAP 1: Never use std::lower_bound on std::set!
s.lower_bound(x);                 // O(log N) - CORRECT
std::lower_bound(s.begin(), s.end(), x); // O(N) - TLE! (Iterators cannot jump)
// TRAP 2: multiset::erase(val) deletes ALL copies!
ms.erase(val);                    // O(log N + count) - erases ALL instances of val
ms.erase(ms.find(val));           // O(log N) - erases ONLY ONE instance

// --- UNORDERED SET / MAP (Hash Table) ---
// insert, erase, find, count: O(1) average, O(N) worst-case under collisions

// --- STRING OPERATIONS ---
s += c, s.push_back(c)            // O(1) amortized
s = s + c                         // O(N) - Copies entire string! TLE in loops!
s.substr(pos, len)                // O(len) - Copies characters
s.find(pat), s.rfind(pat)         // O(N * M)
s.replace(), s.insert(), s.erase()// O(N)
stoi(s), to_string(x)             // O(len)

// --- ESSENTIAL ALGORITHMS ---
nth_element(a.begin(), a.begin() + k, a.end()); // O(N) average: puts k-th smallest at index k
lower_bound(a.begin(), a.end(), x);   // O(log N) on sorted random-access
upper_bound(a.begin(), a.end(), x);   // O(log N) on sorted random-access
unique(a.begin(), a.end());           // O(N) - requires sorted array
// Remove duplicates idiom:
a.erase(unique(a.begin(), a.end()), a.end());   // O(N)
accumulate(a.begin(), a.end(), 0LL);  // O(N) - use 0LL to prevent 32-bit overflow

// --- COORDINATE COMPRESSION & 2D PREFIX SUM ---
vector<ll> xs = a;
sort(xs.begin(), xs.end());
xs.erase(unique(xs.begin(), xs.end()), xs.end());
auto id = [&](ll x) { return lower_bound(xs.begin(), xs.end(), x) - xs.begin(); };
// 2D Prefix Sum (1-indexed):
// P[x][y] = a[x][y] + P[x-1][y] + P[x][y-1] - P[x-1][y-1];
// rect(x1,y1..x2,y2) = P[x2][y2] - P[x1-1][y2] - P[x2][y1-1] + P[x1-1][y1-1];
```

##### bits
```cpp
// ================================================================
// BITS & BITSET CHEATSHEET
// Always use 1LL when bit-shifting 64-bit integers: (1LL << i)
// ================================================================

// --- GCC 64-bit Built-ins ---
__builtin_popcountll(n); // Number of set bits
__builtin_clzll(n);      // Leading zeros (63 - clzll(n) = highest set bit, 0-indexed)
__builtin_ctzll(n);      // Trailing zeros (index of lowest set bit, 0-indexed)

// --- Bit Operations (64-bit safe) ---
check_bit(n, i)     : (n & (1LL << i)) != 0
set_bit(n, i)       : n | (1LL << i)
clear_bit(n, i)     : n & ~(1LL << i)
toggle_bit(n, i)    : n ^ (1LL << i)
lowest_set_bit(n)   : n & (-n)
clear_lowest_bit(n) : n & (n - 1)
n_set_bits(n)       : (1LL << n) - 1            // e.g. 3 -> 0b111 (7)
is_power_of_two(n)  : n > 0 && !(n & (n - 1))

// --- Submask Enumeration (Iterates all submasks of mask in O(3^n) total) ---
for (int sub = mask; sub > 0; sub = (sub - 1) & mask) { /* process sub */ }

// --- Bit Math Identities ---
// a + b = (a ^ b) + 2 * (a & b)
// a + b = (a | b) + (a & b)
// a ^ b = (a | b) - (a & b)

// --- std::bitset<SIZE> ---
// Size must be compile-time constant. Operations are ~64x faster than bool array.
bitset<SIZE> b;              // All 0s
bitset<SIZE> b(val);         // From integer val (or bitset<SIZE> b("1010"))
b.set(pos), b.reset(pos)     // Set to 1, reset to 0
b.flip(pos), b.flip()        // Toggle bit at pos, invert all bits
b.count()                    // Number of set bits (popcount)
b.any(), b.none(), b.all()   // True if any / none / all bits are set
b.to_ullong()                // Convert to unsigned long long (<= 64 bits)
b.to_string()                // Convert to "0101..." string
// Bitwise operators between same-size bitsets: &, |, ^, ~, <<, >>
```

##### general_tips
- **Division**: Do as little division as possible; prefer multiplication and modular inverse.
- **Floating Point Precision**: `float` (least) < `double` < `long double` (most).
- **Float Comparisons**: Never use `a == b`; always use `fabs(a - b) < 1e-9`.
- **Integer Overflow**: Watch for $N \cdot (N - 1) / 2$, large sums, powers, and bit shifts (`1LL << k`).
- **Binary Search Precision**: Using a fixed number of iterations (e.g. 80–100) is far more reliable than `while (hi - lo > eps)`.
- **Bounds Check**: Out of bounds and negative indices cause silent RTE / WA. Check graph index 1 vs 0.
- **Loop Variables**: Never shadow outer loop variables in inner loops (`i`, `j`).
- **Randomization Trick**: To bypass anti-hash/anti-quicksort test cases, shuffle with high-precision clock:
  - `auto s = chrono::steady_clock::now();`
  - `mt19937_64 rng(s.time_since_epoch().count());`
  - `shuffle(a.begin(), a.end(), rng);`
- **Trigonometry**: `sin`, `cos`, `atan2` work with radians. To convert: $\text{deg} = \text{rad} \cdot \frac{180}{\pi}$, $\text{rad} = \text{deg} \cdot \frac{\pi}{180}$.
- **Modulo Properties**:
  - $(a + b) \pmod m = ((a \bmod m) + (b \bmod m)) \bmod m$
  - $(a - b) \pmod m = ((a \bmod m) - (b \bmod m) + m) \bmod m$
  - $(a \cdot b) \pmod m = ((a \bmod m) \cdot (b \bmod m)) \bmod m$
  - $(a / b) \pmod m = (a \cdot b^{m - 2}) \bmod m \quad (\text{for prime } m)$
  - If $a \bmod k = b \bmod k$, then $(a - b) \bmod k = 0$.
- **Heavy-Light String Trick**: If string length $> \sqrt{\text{max\_length}}$, use polynomial hashing; else use Trie.
- **DP Patterns & Pitfalls**:
  - **0/1 Knapsack (1D)**: Loop capacity `w` descending (`W` down to `wt[i]`); ascending becomes unbounded knapsack.
  - **Subset Sum Bitset**: `bitset<S+1> dp; dp[0] = 1; for (int x : a) dp |= (dp << x);`
  - **DP Optimizations**: D&C ($opt[k][i]$ monotone $\to O(n \log n)$); Knuth ($opt[l][r-1] \le opt[l][r] \le opt[l+1][r] \to O(n^2)$); CHT/Li Chao (lines $mx+b$).
  - **DP Checklist**: sufficient state, base cases, loop order, `INF` never overflowed/added to, $n=0/1$.

##### lambda_functions
**Syntax:** `[capture](parameters) -> return_type { body \`;}

- **`[&]** — Capture ALL outer variables by reference` (use inside `solve()`):  
  `auto check = [&](ll mid) { return count >= k; \`;}

- **`[]** — Capture NOTHING` (for standalone comparators):  
  `sort(a.begin(), a.end(), [](auto& a, auto& b) { ... \`);}

- **`(auto& a)** — Parameter by reference` (zero-copy for pair/struct/string):  
  `[](const auto& a, const auto& b) { return a.first < b.first; \`}

- **`(auto& self)** — Recursive lambda self-reference`:  
  `auto dfs = [&](auto& self, int u) -> void { self(self, v); \`;}

##### math_reference
###### Combinatorics & Sequences
- **Catalan Numbers**: $C_n = \frac{1}{n+1}\binom{2n}{n} = \binom{2n}{n} - \binom{2n}{n-1}$.
  Recurrence: $C_n = \sum_{i=0}^{n-1} C_i C_{n-1-i}$, with $C_0=1$.
  Values: $1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862$.
  *Models*: Valid brackets of length $2n$, binary trees with $n$ nodes, monotonic paths on grid not crossing diagonal, polygon triangulation into $n-2$ triangles.
- **Stars and Bars**: Ways to choose $k$ terms summing to $n$:
  $x_1 + \dots + x_k = n, \ x_i \ge 0 \implies \binom{n+k-1}{k-1}$; \quad
  $x_i \ge 1 \implies \binom{n-1}{k-1}$.
- **Derangements** (permutations where $\pi(i) \ne i$ for all $i$):
  $D_n = (n-1)(D_{n-1} + D_{n-2}) = n D_{n-1} + (-1)^n \approx \left[\frac{n!}{e}\right]$.
  Values: $D_0=1, D_1=0, D_2=1, D_3=2, D_4=9, D_5=44, D_6=265$.
- **Sum Formulas**:
  $\sum_{i=1}^n i = \frac{n(n+1)}{2}, \quad
  \sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}, \quad
  \sum_{i=1}^n i^3 = \left(\frac{n(n+1)}{2}\right)^2$.

###### Number Theory
- **Euler's Totient Function**: $\phi(n) = n \prod_{p|n} \left(1 - \frac{1}{p}\right)$. Count of $1 \le k \le n$ with $\gcd(k, n) = 1$.
- **Euler's Theorem**: $a^{\phi(m)} \equiv 1 \pmod m$ if $\gcd(a, m) = 1$.
- **Power Reduction (General Modulo)**: For any $a, m$ and $b \ge \phi(m)$:
  $a^b \equiv a^{(b \bmod \phi(m)) + \phi(m)} \pmod m$ (holds even if $\gcd(a, m) \ne 1$).
- **Divisors**: For prime factorization $n = p_1^{e_1} \dots p_k^{e_k}$:
  Count $d(n) = \prod (e_i + 1)$; \quad
  Sum $\sigma(n) = \prod \frac{p_i^{e_i+1}-1}{p_i-1}$.
- **Coprime Sum**: $\sum_{1 \le k \le n, \gcd(k, n)=1} k = \frac{n \cdot \phi(n)}{2} \quad (\text{for } n > 1)$.
- **Lucas' Theorem**: For prime $p$, write $n, k$ in base $p$: $n = \sum n_i p^i$, $k = \sum k_i p^i$:
  $\binom{n}{k} \equiv \prod \binom{n_i}{k_i} \pmod p$.
- \textbf{Legendre ($v_p(n!)$)}: Exponent of prime $p$ in $n!$ is $\sum_{k \ge 1} \lfloor n / p^k \rfloor$ (`while (n) { n /= p; e += n; \`}).
- **Inclusion-Exclusion**: Count in $1..N$ divisible by at least one $d_i$: $\sum_{\emptyset \ne S} (-1)^{|S|+1} \lfloor N / \text{lcm}(S) \rfloor$. Divide before multiplying for $\text{lcm}(a, b) = (a / \gcd(a, b)) \cdot b$.

###### Geometry & Lattice
- **Pick's Theorem**: For simple polygon with integer vertices:
  $A = i + \frac{b}{2} - 1 \iff i = A - \frac{b}{2} + 1$,
  where $A$ = area, $i$ = strictly interior lattice points, $b$ = boundary lattice points:
  $b = \sum_{k=0}^{n-1} \gcd(|x_{k+1}-x_k|, |y_{k+1}-y_k|)$.
- **Heron's Formula**: $s = \frac{a+b+c}{2}, \quad A = \sqrt{s(s-a)(s-b)(s-c)}$.
- **Circles & 3D Solids**: Circle $A = \pi r^2, C = 2\pi r$; Sphere $V = \frac{4}{3}\pi r^3, SA = 4\pi r^2$; Cylinder $V = \pi r^2 h$; Cone $V = \frac{1}{3}\pi r^2 h$.
- **Cross Product Sign**: $(b - a) \times (c - a) > 0 \implies c$ is LEFT of $a \to b$, $< 0 \implies$ RIGHT, $= 0 \implies$ collinear.
- \textbf{Max Manhattan Distance (45$^\circ$ Rotation)}: $|dx| + |dy| = \max(|(x_1+y_1)-(x_2+y_2)|, |(x_1-y_1)-(x_2-y_2)|)$; track $\min/\max$ of $x+y$ and $x-y$.
- **Sum of Manhattan Distances**: $x, y$ independent; after sorting, $v_i$ contributes $i \cdot v_i - \sum_{j<i} v_j$.

###### Probability, Expected Value & Misc
- **Linearity & Indicators**: $E[X+Y] = E[X]+E[Y]$ always (even if dependent). If $X = \sum I_i$, $E[X] = \sum P(\text{event}_i)$. $\text{Var}(X) = E[X^2] - E[X]^2$.
- **Tail Sum**: For $X \in \mathbb{Z}_{\ge 0}$, $E[X] = \sum_{k \ge 1} P(X \ge k)$. Max of $n$ fair $m$-sided dice: $\sum_{x=1}^m \left(1 - \left(\frac{x-1}{m}\right)^n\right)$.
- **Distributions**: First success (Geometric): $E = 1/p$; $r$ successes (Neg. Binomial): $E = r/p$; Uniform on $\{a..b\}$: $E = (a+b)/2$.
- **Josephus (1-indexed)**: $J(1,k)=0,\ J(n,k)=(J(n-1,k)+k) \bmod n$ ($+1$ for 1-indexed). For $k=2$: $2(n - 2^{\lfloor \log_2 n \rfloor}) + 1$.
- **XOR Basis Facts**: For $n$ vectors with basis rank $r$: $2^r$ distinct subset XORs; each representable value occurs in $2^{n-r}$ subsets ($2^{n-r}-1$ nonempty zero-XOR).

##### multi_testcase_guide
```cpp
================================================================
MULTI-TESTCASE GRAPHS GUIDE
================================================================

1. RESET ONLY UP TO N (AVOID O(T * MAXN) TLE)
   for (int i = 1; i <= n; ++i) {
       g[i].clear();
       dist[i] = -1;
       vis[i] = 0;
   }
   // Never: memset(arr, 0, sizeof(arr))

2. READ ALL INPUT BEFORE EARLY EXIT
   // BAD:  if (bad) return; // unread input corrupts next test!
   // GOOD: read all m edges first, then return/print.
   for (int i = 0; i < m; ++i) cin >> u >> v;
   if (bad) { cout << -1 << '\n'; return; }

3. GLOBAL STATIC ARRAYS (FASTER THAN LOCAL VECTORS)
   // Local vector<int> g[n+1] inside solve() causes heap churn.
   // Use global vector<int> g[N] and g[i].clear() up to n.

4. 2D GRID RESET (O(N * M))
   for (int i = 0; i < n; ++i) fill(dist[i], dist[i] + m, -1);

5. PASS BY REFERENCE (AVOID O(V + E) COPY)
   void dfs(int u, const vector<vector<int>>& adj);
```

##### precompile_stdcpp
```text
On terminal run: find /usr/include -name "stdc++.h"
Go to the file path, open terminal there.
On terminal run: g++ -std=c++20 stdc++.h 
```

##### sublime_build
```json
{
    "shell_cmd": "g++ -std=c++20 -DLOCAL $file_name -o $file_base_name && timeout 10s ./$file_base_name<inputf.in>outputf.out",
    "selector": "source.c++",
    "working_dir": "$file_path"
}
```
