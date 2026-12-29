### 📖 Competitive Programming Codebook

#### 📑 Table of Contents

- **Setup & Environment**
  - [Sublime Build](#sublime-build)
  - [Template](#template)
  - [Debugger](#debugger)
  - [Stress Testing: Generator (gen.cpp)](#stress-testing-generator-gencpp)
  - [Stress Testing: Bash Runner (test.sh)](#stress-testing-bash-runner-testsh)

- **Math & Number Theory**
  - [Binary Exponentiation (binpow)](#binary-exponentiation-binpow)
  - [Matrix Exponentiation](#matrix-exponentiation)
  - [Sieve of Eratosthenes](#sieve-of-eratosthenes)
  - [Prime Check (O(sqrt(N)))](#prime-check-osqrtn)
  - [Combinatorics (nCr, nPr modulo m)](#combinatorics-ncr-npr-modulo-m)
  - [Extended GCD, Non-Prime Inverse, Diophantine & CRT](#extended-gcd-non-prime-inverse-diophantine-crt)
  - [XOR Linear Basis](#xor-linear-basis)
  - [Math, Number Theory & Probability Formulas](#math-number-theory-probability-formulas)

- **Data Structures**
  - [Policy Based Data Structure (Ordered Set)](#policy-based-data-structure-ordered-set)
  - [Disjoint Set Union (DSU)](#disjoint-set-union-dsu)
  - [Fenwick Tree (BIT)](#fenwick-tree-bit)
  - [Sparse Table (RMQ)](#sparse-table-rmq)
  - [Trie (Alphabet)](#trie-alphabet)
  - [Bit Trie (XOR Maximum)](#bit-trie-xor-maximum)
  - [Segment Tree](#segment-tree)
  - [Segment Tree with Lazy Propagation](#segment-tree-with-lazy-propagation)
  - [Persistent Segment Tree](#persistent-segment-tree)
  - [Merge Sort Tree](#merge-sort-tree)
  - [Data Structures Tips, Compression & 2D Prefix](#data-structures-tips-compression-2d-prefix)

- **Graphs & Trees**
  - [Breadth-First Search (BFS)](#breadth-first-search-bfs)
  - [Depth-First Search (DFS)](#depth-first-search-dfs)
  - [Iterative DFS](#iterative-dfs)
  - [0-1 BFS (Deque Shortest Path)](#0-1-bfs-deque-shortest-path)
  - [Multi-Source BFS](#multi-source-bfs)
  - [Dijkstra Shortest Path](#dijkstra-shortest-path)
  - [Bellman-Ford Algorithm](#bellman-ford-algorithm)
  - [Floyd-Warshall All-Pairs Shortest Path](#floyd-warshall-all-pairs-shortest-path)
  - [Kruskal Minimum Spanning Tree](#kruskal-minimum-spanning-tree)
  - [Cycle Detection with DFS](#cycle-detection-with-dfs)
  - [Bipartite Graph Check](#bipartite-graph-check)
  - [Topological Sort](#topological-sort)
  - [Strongly Connected Components (SCC - Kosaraju)](#strongly-connected-components-scc---kosaraju)
  - [Bridges and Articulation Points](#bridges-and-articulation-points)
  - [Lowest Common Ancestor (LCA - Binary Lifting)](#lowest-common-ancestor-lca---binary-lifting)
  - [Tree Diameter](#tree-diameter)
  - [Tree Depth and Height](#tree-depth-and-height)
  - [Graph & Multi-Testcase Checklist](#graph-multi-testcase-checklist)

- **DP & Algo**
  - [Longest Common Subsequence (LCS)](#longest-common-subsequence-lcs)
  - [Longest Increasing Subsequence (LIS)](#longest-increasing-subsequence-lis)
  - [Digit DP](#digit-dp)
  - [SOS DP (Submask / Superset Sum)](#sos-dp-submask-superset-sum)
  - [Binary Search](#binary-search)
  - [Ternary Search](#ternary-search)
  - [Mo's Algorithm (Offline Range Queries)](#mos-algorithm-offline-range-queries)
  - [DP Patterns, Optimizations & Checklist](#dp-patterns-optimizations-checklist)

- **Strings**
  - [String Hashing (Polynomial Rolling Hash)](#string-hashing-polynomial-rolling-hash)
  - [Z-Function (Z-Algorithm)](#z-function-z-algorithm)
  - [KMP Prefix Function](#kmp-prefix-function)
  - [Manacher's Algorithm (Longest Palindromic Substring)](#manachers-algorithm-longest-palindromic-substring)

- **Geometry**
  - [Geometry Primitives (Cross, Segment Hit)](#geometry-primitives-cross-segment-hit)
  - [Point in Polygon (Ray Casting)](#point-in-polygon-ray-casting)
  - [Closest Pair of Points](#closest-pair-of-points)
  - [Polygon Area (Shoelace Formula)](#polygon-area-shoelace-formula)
  - [Convex Hull (Monotone Chain)](#convex-hull-monotone-chain)
  - [Geometry, Lattice & Manhattan Formulas](#geometry-lattice-manhattan-formulas)

- **C++ Cheatsheets & Tips**
  - [C++ Pitfalls & Lambda Functions](#c-pitfalls-lambda-functions)
  - [STL Complexity & Idioms](#stl-complexity-idioms)
  - [Bits & Bitset Cheatsheet](#bits-bitset-cheatsheet)

---
#### Setup & Environment

##### Sublime Build
```json
{
    "shell_cmd": "g++ -std=c++20 -DLOCAL $file_name -o $file_base_name && timeout 10s ./$file_base_name<inputf.in>outputf.out",
    "selector": "source.c++",
    "working_dir": "$file_path"
}
```

##### Template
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

##### Debugger
```cpp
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
```

##### Stress Testing: Generator (gen.cpp)
```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long

mt19937_64 rng;
ll rnd(ll a, ll b) { return a + rng() % (b - a + 1); }

int main(int argc, char* argv[]) {
    rng.seed(argc > 1 ? atoi(argv[1]) : 0);
    int n = rnd(1, 10);
    cout << n << '\n';
    // arr:  for(int i=0;i<n;i++) cout<<rnd(1,10)<<" \n"[i+1==n];
    // tree: for(int i=2;i<=n;i++) cout<<rnd(1,i-1)<<' '<<i<<'\n';
    // perm: iota(begin(p),end(p),1); shuffle(begin(p),end(p),rng);
}
```

##### Stress Testing: Bash Runner (test.sh)
```bash
set -e
g++ -O2 -std=c++20 correct.cpp -o correct
g++ -O2 -std=c++20 wrong.cpp -o wrong
g++ -O2 -std=c++20 gen.cpp -o gen

for ((i = 1; ; ++i)); do
    ./gen $i > in
    ./correct < in > ok || break
    ./wrong < in > wa || break
    diff -bB ok wa > /dev/null || break
    echo "Passed: $i"
done
echo "FAIL on test $i:" && cat in
echo "--- WA ---" && cat wa
echo "--- OK ---" && cat ok
```

---
#### Math & Number Theory

##### Binary Exponentiation (binpow)
```cpp
// for m > 2e9: (__int128)ans * x % m
ll binpow(ll x, ll y, ll m = 1e9 + 7) {
    ll ans = 1;
    x %= m;
    while (y > 0) {
        if (y & 1) ans = (ans * x) % m;
        x = (x * x) % m;
        y >>= 1;
    }
    return ans;
}

ll inv(ll x, ll m = 1e9 + 7) {
    return binpow(x, m - 2, m);
}
```

##### Matrix Exponentiation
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

##### Sieve of Eratosthenes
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

##### Prime Check (O(sqrt(N)))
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

##### Combinatorics (nCr, nPr modulo m)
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

##### Extended GCD, Non-Prime Inverse, Diophantine & CRT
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

##### XOR Linear Basis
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

##### Math, Number Theory & Probability Formulas
###### Combinatorics & Sequences
- **Catalan Numbers**: $C_n = \frac{1}{n+1}\binom{2n}{n} = \binom{2n}{n} - \binom{2n}{n-1}$, $C_n = \sum_{i=0}^{n-1} C_i C_{n-1-i}$ ($C_0=1$).
  Values: $1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862$.
  *Models*: valid $2n$-brackets, $n$-node binary trees, grid paths not crossing diagonal, $(n+2)$-gon triangulations.
- **Stars & Bars**: $x_1 + \dots + x_k = n$: $x_i \ge 0 \implies \binom{n+k-1}{k-1}$; \quad $x_i \ge 1 \implies \binom{n-1}{k-1}$.
- **Derangements** ($\pi(i) \ne i$): $D_n = (n-1)(D_{n-1}+D_{n-2}) = n D_{n-1} + (-1)^n \approx \left[\frac{n!}{e}\right]$.
  Values: $D_0=1, D_1=0, D_2=1, D_3=2, D_4=9, D_5=44, D_6=265$.
- **Sum Formulas**: $\sum_{i=1}^n i = \frac{n(n+1)}{2}$, \quad $\sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}$, \quad $\sum_{i=1}^n i^3 = \left(\frac{n(n+1)}{2}\right)^2$.
- **Harmonic & Geometric**: $\sum_{i=1}^n \frac{n}{i} = O(n \log n)$ (divisor/multiple loops); $\sum_{i=0}^{n-1} r^i = \frac{r^n - 1}{r - 1}$ ($r \ne 1$).
- **Log Base Change ($\log_x y$)**: $\log_x y = \frac{\ln y}{\ln x} = \frac{\log_2 y}{\log_2 x}$ (`logl(y) / logl(x)`). Exact integer $\lfloor \log_x y \rfloor$: `int k = 0; while (y >= x) y /= x, k++;`

###### Number Theory & Modulo
- **Modulo Rules**: $(a \pm b) \bmod m = ((a \bmod m) \pm (b \bmod m) + m) \bmod m$; $(a/b) \bmod m = a \cdot b^{m-2} \bmod m$ (prime $m$); $a \equiv b \pmod k \iff k \mid (a-b)$.
- **Euler's Totient & Theorem**: $\phi(n) = n \prod_{p|n} (1 - \frac{1}{p})$ (coprimes in $1..n$); $a^{\phi(m)} \equiv 1 \pmod m$ if $\gcd(a,m)=1$.
- **Power Reduction**: For any $a, m$ and $b \ge \phi(m)$: $a^b \equiv a^{(b \bmod \phi(m)) + \phi(m)} \pmod m$ (works even if $\gcd(a,m) \ne 1$).
- **Divisors** ($n = \prod p_i^{e_i}$): Count $d(n) = \prod (e_i + 1)$; \quad Sum $\sigma(n) = \prod \frac{p_i^{e_i+1}-1}{p_i-1}$; \quad Coprime sum ($n>1$): $\frac{n \cdot \phi(n)}{2}$.
- **Lucas' Theorem** (prime $p$, base-$p$ digits $n_i, k_i$): $\binom{n}{k} \equiv \prod \binom{n_i}{k_i} \pmod p$.
- **Legendre ($v_p(n!)$)**: $\sum_{k \ge 1} \lfloor n / p^k \rfloor$ (`while (n) { n /= p; e += n; }`).
- **Inclusion-Exclusion**: Multiples of $\{d_i\}$ in $1..N$: $\sum_{\emptyset \ne S} (-1)^{|S|+1} \lfloor N / \text{lcm}(S) \rfloor$; $\text{lcm}(a,b) = (a / \gcd(a,b)) \cdot b$.

###### Probability, Expected Value & Misc
- **Linearity & Indicators**: $E[X+Y] = E[X]+E[Y]$ always (even if dependent). If $X = \sum I_i$, $E[X] = \sum P(\text{event}_i)$. $\text{Var}(X) = E[X^2] - E[X]^2$.
- **Tail Sum**: For $X \in \mathbb{Z}_{\ge 0}$, $E[X] = \sum_{k \ge 1} P(X \ge k)$. Max of $n$ fair $m$-sided dice: $\sum_{x=1}^m \left(1 - \left(\frac{x-1}{m}\right)^n\right)$.
- **Distributions**: Geometric (1st success): $E = 1/p$; Neg. Binomial ($r$ successes): $E = r/p$; Uniform $\{a..b\}$: $E = (a+b)/2$.
- **Josephus (1-indexed)**: $J(1,k)=0,\ J(n,k)=(J(n-1,k)+k) \bmod n$ ($+1$ for 1-idx). For $k=2$: $2(n - 2^{\lfloor \log_2 n \rfloor}) + 1$.
- **XOR Basis Facts**: $n$ vectors, basis rank $r \implies 2^r$ distinct subset XORs; each representable value appears $2^{n-r}$ times ($2^{n-r}-1$ nonempty zero-XOR).

---
#### Data Structures

##### Policy Based Data Structure (Ordered Set)
```cpp
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
using namespace __gnu_pbds;

typedef tree<int, null_type, less<int>, rb_tree_tag, tree_order_statistics_node_update> ordered_set;
// find_by_order(k) : returns iterator to kth smallest element (0-indexed)
// order_of_key(v)  : returns number of elements strictly smaller than v
```

##### Disjoint Set Union (DSU)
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

##### Fenwick Tree (BIT)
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

##### Sparse Table (RMQ)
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

##### Trie (Alphabet)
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

##### Bit Trie (XOR Maximum)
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

##### Segment Tree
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

##### Segment Tree with Lazy Propagation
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

##### Persistent Segment Tree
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

##### Merge Sort Tree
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

##### Data Structures Tips, Compression & 2D Prefix
- **Coordinate Compression**: `vector<ll> xs = a; sort(all(xs)); xs.erase(unique(all(xs)), xs.end()); auto id = [&](ll x) { return lower_bound(all(xs), x) - xs.begin(); };` (include all queried/updated values first; preserves order, not distances).
- **2D Prefix Sum** (1-indexed): Build `P[x][y] = a[x][y] + P[x-1][y] + P[x][y-1] - P[x-1][y-1]`. Query $(x_1,y_1)..(x_2,y_2)$: `P[x2][y2] - P[x1-1][y2] - P[x2][y1-1] + P[x1-1][y1-1]`.
- **2D Difference Array** (offline rect add $+v$ on $(x_1,y_1)..(x_2,y_2)$): `D[x1][y1]+=v; D[x2+1][y1]-=v; D[x1][y2+1]-=v; D[x2+1][y2+1]+=v;`, then take 2D prefix sum.
- **Choosing a DS**: Static min/max/gcd $\to$ `SparseTable` ($O(1)$); Point add + prefix/range sum $\to$ `BIT` / `SegTree`; Range update $\to$ `LazySeg`; Offline range freq $\to$ `Mo`; Static range count $\le x$ $\to$ `MSTree`; Dynamic/history $k$-th $\to$ `PST`.

---
#### Graphs & Trees

##### Breadth-First Search (BFS)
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

##### Depth-First Search (DFS)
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

##### Iterative DFS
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

##### 0-1 BFS (Deque Shortest Path)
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

##### Multi-Source BFS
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

##### Dijkstra Shortest Path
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

##### Bellman-Ford Algorithm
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

##### Floyd-Warshall All-Pairs Shortest Path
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

##### Kruskal Minimum Spanning Tree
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

##### Cycle Detection with DFS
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

##### Bipartite Graph Check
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

##### Topological Sort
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

##### Strongly Connected Components (SCC - Kosaraju)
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

##### Bridges and Articulation Points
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

##### Lowest Common Ancestor (LCA - Binary Lifting)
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

##### Tree Diameter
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

##### Tree Depth and Height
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

##### Graph & Multi-Testcase Checklist
- **Reset Only Up To $n$**: Loop `1..n` to clear `g[i]`, `dist[i]`, `vis[i]`; never `memset` full `MAXN` per testcase (avoids $O(T \cdot \text{MAXN})$ TLE).
- **Read All Input Before Early Exit**: Always finish reading all $m$ edges before returning on impossible cases, or unread input corrupts the next testcase.
- **Global Arrays vs Local Vectors**: Prefer global `g[N]` cleared up to $n$ (or pass `auto& g` by reference to avoid $O(V+E)$ copies).
- **2D Grid Reset**: `for (int i = 0; i < n; ++i) fill(dist[i], dist[i] + m, -1);` ($O(NM)$).
- **8 MB Stack Judges (Toph / SPOJ)**: Recursive DFS on depth $\sim 10^5$ can stack overflow; use `dfs_iter`.

---
#### DP & Algo

##### Longest Common Subsequence (LCS)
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

##### Longest Increasing Subsequence (LIS)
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

##### Digit DP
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

##### SOS DP (Submask / Superset Sum)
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

##### Binary Search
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

##### Ternary Search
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

##### Mo's Algorithm (Offline Range Queries)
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

##### DP Patterns, Optimizations & Checklist
- **0/1 Knapsack (1D)**: Loop capacity `w` descending (`W` down to `wt[i]`); ascending turns into unbounded knapsack.
- **Subset Sum Bitset**: `bitset<S+1> dp; dp[0] = 1; for (int x : a) dp |= (dp << x);` ($O(NS / 64)$).
- **DP Optimizations**:
  - **D&C DP**: $dp[k][i] = \min_{j<i}(prev[j] + cost(j+1, i))$ with monotone $opt[k][i] \to O(n \log n)$ per layer.
  - **Knuth DP**: Interval DP with $opt[l][r-1] \le opt[l][r] \le opt[l+1][r] \to O(n^2)$.
  - **CHT / Li Chao**: Transitions of form $mx + b$ (monotone slopes or dynamic Li Chao tree).
- **DP Checklist**: (1) state sufficient? (2) base cases right? (3) loop order preserves old states? (4) impossible states `INF` and never overflowed? (5) test $n=0/1$.

---
#### Strings

##### String Hashing (Polynomial Rolling Hash)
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

##### Z-Function (Z-Algorithm)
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

##### KMP Prefix Function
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

##### Manacher's Algorithm (Longest Palindromic Substring)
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

---
#### Geometry

##### Geometry Primitives (Cross, Segment Hit)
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

##### Point in Polygon (Ray Casting)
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

##### Closest Pair of Points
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

##### Polygon Area (Shoelace Formula)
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

##### Convex Hull (Monotone Chain)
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

##### Geometry, Lattice & Manhattan Formulas
- **Cross Product Sign**: $(b - a) \times (c - a) > 0 \implies c$ is LEFT of $a \to b$, $< 0 \implies$ RIGHT, $= 0 \implies$ collinear.
- **Dot Product**: $(b-a) \cdot (c-a) = |b-a||c-a|\cos\theta$ ($>0$ acute, $=0$ perpendicular, $<0$ obtuse).
- **Point-to-Line Distance**: Distance from $p$ to line $ab$ is $\frac{|(b-a) \times (p-a)|}{|b-a|}$.
- **Pick's Theorem** (integer polygon): $A = i + \frac{b}{2} - 1 \iff i = A - \frac{b}{2} + 1$, where $b = \sum_{k=0}^{n-1} \gcd(|x_{k+1}-x_k|, |y_{k+1}-y_k|)$.
- **Heron's Formula**: $s = \frac{a+b+c}{2}, \quad A = \sqrt{s(s-a)(s-b)(s-c)}$.
- **Circles & 3D Solids**: Circle $A = \pi r^2, C = 2\pi r$; Sphere $V = \frac{4}{3}\pi r^3, SA = 4\pi r^2$; Cylinder $V = \pi r^2 h$; Cone $V = \frac{1}{3}\pi r^2 h$.
- **Trigonometry**: `sin`, `cos`, `atan2` use radians: $\text{deg} = \text{rad} \cdot \frac{180}{\pi}$, $\text{rad} = \text{deg} \cdot \frac{\pi}{180}$.
- **Max Manhattan Distance (45$^\circ$ Rotation)**: $|dx| + |dy| = \max(|(x_1+y_1)-(x_2+y_2)|, |(x_1-y_1)-(x_2-y_2)|)$; track $\min/\max$ of $x+y$ and $x-y$.
- **Sum of Manhattan Distances**: $x, y$ independent; after sorting, $v_i$ contributes $i \cdot v_i - \sum_{j<i} v_j$.

---
#### C++ Cheatsheets & Tips

##### C++ Pitfalls & Lambda Functions
###### General Pitfalls & Idioms
- **Division & Floats**: Prefer multiplication/mod-inverse over division. Never compare floats with `==`; use `fabs(a - b) < 1e-9`.
- **Integer Overflow**: Watch $N(N-1)/2$, sums, powers, and bit shifts (`1LL << k`).
- **Float Binary Search**: Use fixed iterations (80–100), not `while (hi - lo > eps)`.
- **Bounds & Indexing**: Out-of-bounds/negative indices cause silent WA/RTE; always double-check 0 vs 1 indexing.
- **Clean Array Print**: `cout << a[i] << " \n"[i + 1 == n];` (index `0` = space, `1` = newline).
- **Anti-Hack Shuffle**: `mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count()); shuffle(all(a), rng);`
- **Print `__int128**`: `string s; if (x < 0) { cout << '-'; x = -x; } do { s += '0' + (int)(x % 10); x /= 10; } while (x); reverse(all(s)); cout << s;`
- **Interactive Problems**: Flush after every query (`cout << endl;` or `cout.flush();`); don't keep `endl` defined as `'\n'` without flushing.
- **Heavy-Light String Trick**: If $|s| > \sqrt{\text{max\_len}}$, use polynomial hashing; else use Trie.

###### Lambda Functions
**Syntax:** `[capture](params) -> ret { body };`
- **`[&]`** (capture all by ref, inside `solve()`): `auto ok = [&](ll mid) { return cnt >= k; };`
- **`[]`** (capture nothing, comparators): `sort(all(a), [](auto& a, auto& b) { return a.first < b.first; });`
- **`(auto& self)`** (recursive lambda): `auto dfs = [&](auto& self, int u) -> void { self(self, v); };`

##### STL Complexity & Idioms
Unlisted container ops (`push_back`, `front`, `back`, `size`, `[]`) are $O(1)$.

###### Non-$O(1)$ Container Operations
- **Vector / Deque**: `clear`, `insert`, `erase` $\to O(N)$.
- **String concat**: `s = s + c` $\to O(N)$; use `s += c` $O(1)$.
- **String ops**: `substr`, `stoi`, `to_string` $\to O(\text{len})$; `find` $\to O(NM)$; `insert/erase` $\to O(N)$.
- **Set / Map / Multiset**: ops $\to O(\log N)$, `clear` $\to O(N)$, max = `*prev(s.end())`.

###### Traps, Parsing & Idioms
- **Set `lower_bound**`: Use `s.lower_bound(x)` ($O(\log N)$), never `std::lower_bound(all(s), x)` ($O(N)$ TLE).
- **Multiset `erase**`: `ms.erase(x)` deletes *all* copies. Use `ms.erase(ms.find(x))` for one.
- **Min-Heap PQ**: `priority_queue<int, vector<int>, greater<>> pq;`
- **Comparator**: `struct Cmp { bool operator()(auto a, auto b) { return a.second > b.second; } };`
- **`unordered_map** Anti-Hack`: `mp.reserve(1 << 18); mp.max_load_factor(0.25);`
- **`stringstream** (parse a line)`: `getline(cin >> ws, line); stringstream ss(line);`  
  `string w; while (ss >> w) { ... }`
- **Algorithms**:  
  `nth_element(a.begin(), a.begin() + k, a.end())` ($O(N)$ avg)  
  `a.erase(unique(all(a)), a.end())` (dedup sorted)  
  `accumulate(all(a), 0LL)` (`0LL` avoids 32-bit overflow)

##### Bits & Bitset Cheatsheet
Always use `1LL << i` for 64-bit shifts.

###### Built-ins & Binary Print
- `__builtin_popcountll(n)` — count of set bits
- `__builtin_clzll(n)` — leading 0s (MSB = `63 - clzll(n)`)
- `__builtin_ctzll(n)` — trailing 0s (LSB index, 0-idx)
- `__lg(n)` — $\lfloor \log_2 n \rfloor$
- **Print Binary**: `cout << bitset<32>(n) << '\n';`

###### Bit Operations (64-bit)
- **Check**: `(n >> i) & 1`
- **Set**: `n | (1LL << i)`
- **Clear**: `n & ~(1LL << i)`
- **Toggle**: `n ^{` (1LL << i)}
- **Lowest Bit**: `n & -n`
- **Clear Lowest**: `n & (n - 1)`
- **$k$ Ones**: `(1LL << k) - 1`
- **Power of 2**: `n > 0 && !(n & (n - 1))`

###### Loops, Identities & Bitset
- **Iterate Set Bits**: `while (m) { int b = __builtin_ctzll(m); m &= m - 1; }`
- **Iterate Submasks** ($O(3^n)$ total): `for (int s = m; s > 0; s = (s - 1) & m) {}`
- **Bit Identities**: $a + b = (a \oplus b) + 2(a \& b) = (a | b) + (a \& b)$ and $a \oplus b = (a | b) - (a \& b)$
- **Prefix XOR**: `px[r + 1] ^{` px[l]}
- **`std::bitset<N>`** (fixed $N$, $\sim 64\times$ faster): `set`, `reset`, `flip`, `count`, `to_ullong`
- **Iterate Bitset 1s**: `for (int i = b._Find_first(); i < N; i = b._Find_next(i))`
