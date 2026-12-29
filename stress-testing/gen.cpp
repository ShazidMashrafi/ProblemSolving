#include <bits/stdc++.h>
using namespace std;
#define ll long long

mt19937_64 rng;
ll rnd(ll a, ll b) { return a + rng() % (b - a + 1); }

int main(int argc, char* argv[]) {
    rng.seed(argc > 1 ? atoi(argv[1]) : 0);
    int n = rnd(1, 10);
    cout << n << '\n';
    // arr:  for(int i=0;i<n;i++) cout<<rnd(1,10)<<" \n"[i+1==n];
    // tree: for(int i=2;i<=n;i++) cout<<rnd(1,i-1)<<' '<<i<<'\n';
    // perm: iota(begin(p),end(p),1); shuffle(begin(p),end(p),rng);
}
