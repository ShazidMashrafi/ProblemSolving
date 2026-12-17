// closest_pair(p) -> min squared distance, O(n log n) (p: vector<Point>)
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
