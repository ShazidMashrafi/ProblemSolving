// SegTree st(a); or SegTree st(n); (0-indexed)
struct SegTree {
    struct Node {
        ll val = 0; // neutral: sum/gcd: 0, min: INF, max: -INF
        Node() {}
        Node(ll v) { // leaf value (add fields for multi-value)
            val = v;
        }
    };

    Node merge(const Node& a, const Node& b) {
        Node res;
        res.val = a.val + b.val; // min(a,b), max(a,b), gcd(a,b)
        return res;
    }

    int n;
    vector<Node> tree;

    SegTree(int n = 0) : n(n), tree(2 * n) {}
    SegTree(auto& arr) { build(arr); }

    void build(auto& arr) {
        n = arr.size();
        tree.assign(2 * n, Node());
        for (int i = 0; i < n; i++) tree[n + i] = Node(arr[i]);
        for (int i = n - 1; i > 0; --i) tree[i] = merge(tree[i << 1], tree[i << 1 | 1]);
    }

    void update(int p, const Node& val) {
        for (tree[p += n] = val; p > 1; p >>= 1) {
            tree[p >> 1] = merge(tree[p & ~1], tree[p | 1]);
        }
    }

    void add(int p, const Node& val) {
        update(p, merge(tree[p + n], val));
    }

    // inclusive [l, r]
    Node query(int l, int r) {
        Node resL, resR;
        for (l += n, r += n + 1; l < r; l >>= 1, r >>= 1) {
            if (l & 1) resL = merge(resL, tree[l++]);
            if (r & 1) resR = merge(tree[--r], resR);
        }
        return merge(resL, resR);
    }
};