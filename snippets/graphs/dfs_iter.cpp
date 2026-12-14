// (1-indexed)
vector<bool> vis(n + 1, false);
vector<int> st = {1}; // for backtrack: vector<pair<int, int>> st = {{1, 0}};
while (!st.empty()) {
    int u = st.back(); // auto [u, state] = st.back();
    st.pop_back();
    // if (state == 1) { /* on exit */ continue; }
    if (vis[u]) continue;
    vis[u] = true;
    // st.push_back({u, 1}); // push exit before children
    for (int v : g[u]) {
        if (!vis[v]) st.push_back(v); // st.push_back({v, 0});
    }
}
