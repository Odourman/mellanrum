// Host-only geometric model. This does not assemble or run any Atari cartridge.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <queue>
#include <vector>
#include <set>
using namespace std;
constexpr int G=27,H=11,N=48*48*4;
int nextc[48][4];
int enc(int o,int p,int d){return (o*48+p)*4+d;}
int patrol(uint64_t mask,int p,int d,int shield){
 for(int i=0;i<4;i++){int q=nextc[p][d];if(q>=0&&q!=shield&&!(mask>>q&1))return q*4+d;d=(d+1)&3;}return p*4+d;
}
uint64_t rng=0x9fe7867da3be711dull;
uint64_t randu(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
int draw(int n){return randu()%n;}
int main(int argc,char**argv){
 int samples=argc>1?atoi(argv[1]):20000;for(int u=0;u<48;u++){
 nextc[u][0]=u%8==7?-1:u+1;nextc[u][1]=u>=40?-1:u+8;nextc[u][2]=u%8==0?-1:u-1;nextc[u][3]=u<8?-1:u-8;}
 puts("id,mask,owl,p1,heading,shortest,safe_states,safe_edges,fatal_edges,blocked_edges,max_distance,nonfatal_without_p1,safe_trap_states");
 for(int it=0;it<samples;it++){
  uint64_t mask=0;int t=5+draw(13);while(__builtin_popcountll(mask)<t){int u=draw(48);if(u!=G&&u!=H)mask|=1ull<<u;}
  int o=draw(48),p=draw(48),d=draw(4);if(o==p||o==G||p==G||o==H||p==H||(mask>>o&1)||(mask>>p&1))continue;
  int root=enc(o,p,d);
  array<array<int,4>,N> e{};
  array<int,N> ix;ix.fill(-1);ix[root]=0;vector<int> st{root};
  int safe=0,fatal=0,blocked=0;
  for(unsigned i=0;i<st.size();i++){
    int z=st[i],a=z/(4*48),b=z/4%48,c=z%4;
    for(int dir=0;dir<4;dir++){
      int j=a;
      while(true){int k=nextc[j][dir];if(k<0||k==b||(mask>>k&1))break;j=k;if(k==H)break;}
      if(j==a){blocked++;e[i][dir]=-3;continue;}
      if(j==H){fatal++;e[i][dir]=-2;continue;}
      if(j==G){e[i][dir]=-1;continue;}
      int q=patrol(mask,b,c,j),y=enc(j,q>>2,q&3);
      if(ix[y]<0){ix[y]=st.size();st.push_back(y);}
      e[i][dir]=ix[y];safe++;
    }
  }
  vector<vector<int>> rev(st.size());
  vector<int> dist(st.size(),-1);queue<int> Q;
  for(unsigned i=0;i<st.size();i++){
   for(auto j:e[i]){if(j>=0)rev[j].push_back(i);else if(j==-1&&dist[i]<0){dist[i]=1;Q.push(i);}}
  }
  while(!Q.empty()){int j=Q.front();Q.pop();for(int k:rev[j])if(dist[k]<0){dist[k]=dist[j]+1;Q.push(k);}}
  if(dist[0]<5||dist[0]>25)continue;
  int traps=count(dist.begin(),dist.end(),-1);
  // Counterfactual: frozen/removed P1 (no obstruction at all). This is not a game rule.
  int dd[48];fill(dd,dd+48,-1);Q.push(o);dd[o]=0;int no=-1;
  while(!Q.empty()){int j=Q.front();Q.pop();for(int v=0;v<4;v++){int k=j;while(true){int f=nextc[k][v];if(f<0||(mask>>f&1))break;k=f;if(k==H)break;}if(k==H||dd[k]>=0)continue;dd[k]=dd[j]+1;Q.push(k);}}no=dd[G];
  printf("%d,%012llx,%d,%d,%d,%d,%zu,%d,%d,%d,%d,%d,%d\n",it,(unsigned long long)mask,o,p,d,dist[0],st.size(),safe,fatal,blocked,*max_element(dist.begin(),dist.end()),no,traps);
 }
}
