#include <array>
#include <algorithm>
#include <bitset>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
using Bits=std::bitset<218>;
struct Row {Bits mask; std::array<int,15> pts;};
struct State {Bits may,red;};
struct Node {size_t start,stop;State s;int depth;};
std::vector<Row> rows;std::vector<unsigned char> tape;std::vector<Node> gates;
uint64_t nodes=0,leaves=0,forced=0;int maxDepth=0;int gateLimit=1700; std::vector<std::pair<int,bool>> decisions; std::ofstream top("work/green15-partition/top.jsonl");
State choose(State s,int p){
 for(int q=0;q<218;q++) if(s.red[q]){
  int x=2*p-q;if(x>=0&&x<218)s.may.reset(x);
  x=2*q-p;if(x>=0&&x<218)s.may.reset(x);
  if((p+q)%2==0)s.may.reset((p+q)/2);
 }
 s.may.set(p);s.red.set(p);return s;
}
void dfs(State s,int dep){
 const State initial=s;size_t start=tape.size(),gstart=gates.size();
 nodes++;maxDepth=std::max(maxDepth,dep);
 if(nodes%100000==0)std::cerr<<"nodes "<<nodes<<" leaves "<<leaves<<" tape "<<tape.size()<<" depth "<<maxDepth<<"\n";
 while(true){
  int unit=-1,best=16;Bits pool;std::array<double,218> score{};
  for(auto &row:rows){
   if((row.mask&s.red).any())continue;
   Bits rem=row.mask&s.may;int c=rem.count();
   if(c==0){leaves++;return;}
   if(c==1){if(unit<0)for(int p:row.pts)if(rem[p]){unit=p;break;}continue;}
   if(c<best){best=c;pool=rem;}
   double w=c<=8 ? 1.0/(1u<<(2*(c-2))) : 0;
   for(int p:row.pts)if(rem[p])score[p]+=w;
  }
  if(unit>=0){forced++;s=choose(s,unit);continue;}
  if(best==16){std::cerr<<"SAT MODEL\n"<<s.red<<"\n";std::exit(2);}
  int p=-1;double val=-1;
  for(int q=0;q<218;q++) if(pool[q]&&score[q]>val){val=score[q];p=q;}
  tape.push_back((unsigned char)p);
  size_t first=tape.size();
  decisions.push_back({p,true}); dfs(choose(s,p),dep+1); decisions.pop_back();
  size_t middle=tape.size(); s.may.reset(p);
  decisions.push_back({p,false}); dfs(s,dep+1); decisions.pop_back();
  if(dep<12){
   top << "{\"path\":[";
   for(size_t j=0;j<decisions.size();j++){if(j)top<<',';top<<'['<<decisions[j].first<<','<<(decisions[j].second?"true":"false")<<']';}
   top<<"],\"point\":"<<p<<",\"left\":"<<middle-first<<",\"right\":"<<tape.size()-middle<<",\"start\":"<<start<<",\"stop\":"<<tape.size()<<"}\n";
  }
  break;
 }
 size_t count=tape.size()-start;
 if(count<=size_t(gateLimit)){
  gates.resize(gstart);gates.push_back({start,tape.size()+1,initial,dep});
 }
}
std::string hex(Bits b){const char *h="0123456789abcdef";std::string s;for(int i=54;i>=0;i--){int n=0;for(int j=0;j<4;j++)if(i*4+j<218&&b[i*4+j])n|=1<<j;s+=h[n];}return "0x"+s;}
int main(int argc,char**argv){
 int p=argc>1?std::atoi(argv[1]):121;
 if(argc>2)gateLimit=std::atoi(argv[2]);
 for(int d=1;d<=15;d++)for(int a=0;a+14*d<218;a++){Row row;for(int t=0;t<15;t++){row.pts[t]=a+t*d;row.mask.set(a+t*d);}rows.push_back(row);}
 State s;s.may.set();for(int q=109;q<p;q++)s.may.reset(q);s=choose(choose(s,108),p);s.may.reset(217);
 dfs(s,0);
 std::ofstream out("work/green15-partition/tape.bin",std::ios::binary);out.write((char*)tape.data(),tape.size());out.close();
 std::ofstream gs("work/green15-partition/gates.tsv");
 for(auto&g:gates)gs<<g.start<<'\t'<<g.stop<<'\t'<<hex(g.s.may)<<'\t'<<hex(g.s.red)<<'\t'<<g.depth<<'\n';
 std::cerr<<"DONE nodes="<<nodes<<" leaves="<<leaves<<" tape="<<tape.size()<<" gates="<<gates.size()<<" forced="<<forced<<" depth="<<maxDepth<<"\n";
}
