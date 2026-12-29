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
