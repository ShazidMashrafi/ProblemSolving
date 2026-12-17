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
