// LazySeg st(a); or LazySeg st(n); (0-indexed)
struct LazySeg {
    struct Node {
        ll val = 0; // neutral: sum: 0, min: INF, max: -INF
        Node() {}
        Node(ll v) { // leaf value (add fields for multi-value)
            val = v;
        }
    };

    Node merge(const Node& a, const Node& b) {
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
