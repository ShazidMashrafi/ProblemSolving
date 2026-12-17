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
