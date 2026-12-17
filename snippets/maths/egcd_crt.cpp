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
