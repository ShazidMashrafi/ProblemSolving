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
