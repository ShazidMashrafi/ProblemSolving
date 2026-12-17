// cross(a, b, c): >0 LEFT, <0 RIGHT, 0 collinear; seg_hit(a, b, c, d): bool
struct Point {
    ll x, y;
};

ll cross(Point a, Point b, Point c) {
    return (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x);
}

int sgn(ll v) { return (v > 0) - (v < 0); }

bool on_seg(Point a, Point b, Point p) {
    return !cross(a, b, p) && min(a.x, b.x) <= p.x && p.x <= max(a.x, b.x)
                           && min(a.y, b.y) <= p.y && p.y <= max(a.y, b.y);
}

bool seg_hit(Point a, Point b, Point c, Point d) {
    if (sgn(cross(a, b, c)) * sgn(cross(a, b, d)) < 0 &&
        sgn(cross(c, d, a)) * sgn(cross(c, d, b)) < 0) return true;
    return on_seg(a, b, c) || on_seg(a, b, d) || on_seg(c, d, a) || on_seg(c, d, b);
}
