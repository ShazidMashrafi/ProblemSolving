// SOS DP: F[mask] = sum of f[sub] for sub <= mask, O(n*2^n)
void sos_dp(int n, auto& f) {
    for (int b = 0; b < n; ++b) {
        for (int mask = 0; mask < (1 << n); ++mask) {
            if (mask & (1 << b)) f[mask] += f[mask ^ (1 << b)];
            // superset: if (!(mask & (1<<b))) f[mask]+=f[mask|(1<<b)];
        }
    }
}
