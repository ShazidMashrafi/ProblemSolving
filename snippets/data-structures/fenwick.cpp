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
