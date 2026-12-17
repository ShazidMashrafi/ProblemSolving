// requires geo_base (Point, cross, on_seg)
// point_in_poly(p, q) -> 1: INSIDE, 0: BOUNDARY, -1: OUTSIDE (O(n))
int point_in_poly(auto& p, Point q) {
    int n = p.size();
    bool in = false;
    for (int i = 0; i < n; ++i) {
        Point a = p[i], b = p[(i + 1) % n];
        if (on_seg(a, b, q)) return 0;
        if ((a.y > q.y) != (b.y > q.y)
            && (cross(a, b, q) > 0) == (b.y > a.y)) {
            in ^= 1;
        }
    }
    return in ? 1 : -1;
}
