#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <fstream>
#include <iostream>
#include <iterator>
#include <dlfcn.h>
#include <string>
struct Var{const char* key;const char* value;}; struct Game{const char* path;const void* data;size_t size;const char* meta;};
static uint8_t input=0;static unsigned calls=0;static uint64_t samples=0;static bool valid_video=false;
static bool env(unsigned cmd,void* data){if(cmd==10)return *(int*)data==1;if(cmd==15){auto*v=(Var*)data;const char*k=v->key;if(!strcmp(k,"stella_console"))v->value="ntsc";else if(!strcmp(k,"stella_phosphor"))v->value="off";else if(!strcmp(k,"stella_stereo"))v->value="on";else if(!strcmp(k,"stella_filter"))v->value="disabled";else if(!strcmp(k,"stella_palette"))v->value="standard";else return false;return true;}if(cmd==17){*(bool*)data=false;return true;}return cmd==8||cmd==11||cmd==16||cmd==32||cmd==35||cmd==37;}
static void video(const void*d,unsigned w,unsigned h,size_t){calls++;valid_video=d&&w==160&&h==228;}
static void sample(int16_t,int16_t){samples++;}static size_t batch(const int16_t*,size_t n){samples+=n;return n;}static void poll(){}static int16_t inputs(unsigned port,unsigned device,unsigned,unsigned key){return port==0&&device==1&&((key==10&&(input&2))||(key<8&&key!=1&&(input&(1u<<(key==2?3:key==3?2:key)))))?1:0;}
static void* lib;template<class T>T sym(const char*n){void*x=dlsym(lib,n);if(!x){fprintf(stderr,"missing %s\n",n);exit(2);}return (T)x;}
static std::vector<uint8_t> read(const char*p){std::ifstream f(p,std::ios::binary);if(!f)exit(3);return {std::istreambuf_iterator<char>(f),{}};}
struct Map {int owl,h,dir,budget;const char* route;};
static Map maps[]={
 {46,2,1,48,"EWENWWSE"},
 {44,12,3,48,"EWENSNWSENW"},
 {6,34,3,48,"SWENWESWNWEW"},
 {7,4,0,48,"WESWEWNWESWEWSWN"},
 {14,43,1,48,"ESWEWEWEWEWNEWEW"},
 {8,14,2,57,"SESWNESEWNEWWSEWNWE"},
 {40,38,3,60,"EWEWEWEWEWEWNNEWENSW"},
 {42,10,3,63,"EWEWEWNWSENSSEENSWENW"},
};
int main(int argc,char** argv){
 if(argc!=7)return 2;
 lib=dlopen(argv[1],RTLD_NOW);if(!lib){fprintf(stderr,"%s\n",dlerror());return 2;}auto rom=read(argv[2]);if(rom.size()!=16384)return 3;
 sym<void(*)(bool(*)(unsigned,void*))>("retro_set_environment")(env);
 sym<void(*)(void(*)(const void*,unsigned,unsigned,size_t))>("retro_set_video_refresh")(video);
 sym<void(*)(void(*)(int16_t,int16_t))>("retro_set_audio_sample")(sample);
 sym<void(*)(size_t(*)(const int16_t*,size_t))>("retro_set_audio_sample_batch")(batch);
 sym<void(*)(void(*)())>("retro_set_input_poll")(poll);
 sym<void(*)(int16_t(*)(unsigned,unsigned,unsigned,unsigned))>("retro_set_input_state")(inputs);
 sym<void(*)()>("retro_init")();sym<void(*)(unsigned,unsigned)>("retro_set_controller_port_device")(0,1);
 Game g{argv[2],rom.data(),rom.size(),nullptr};if(!sym<bool(*)(const Game*)>("retro_load_game")(&g))return 3;
 auto ram=(const uint8_t*)sym<void*(*)(unsigned)>("retro_get_memory_data")(2);
 auto tick=sym<void(*)()>("retro_run");auto scan=sym<unsigned(*)()>("retro_health_scanlines");
 std::ofstream tape(argv[3],std::ios::binary);int count=0,current=0,rng=0;
 auto state=[&](){fprintf(stderr,"frame %d score %02x%02x%02x slot %d map %d UCmode %d title %d pose %d %d %d occIndex %d budget %d lock/tail %d death %d arm %d busy %d\n",count,ram[0x78],ram[0x77],ram[0x76],ram[5],ram[4],ram[0x7a],ram[0x26],ram[0],ram[1],ram[2],ram[0x13],ram[0x33],ram[0x2e],ram[0x2b],ram[0x31],ram[8]);};
 auto ck=[&](bool ok,const char* label){if(!ok){fprintf(stderr,"FAIL %s\n",label);state();exit(5);}};
 auto run=[&](uint8_t u,int n=1){
  for(int j=0;j<n;j++){input=u;tape.put(u);
   calls=0;valid_video=false;samples=0;tick();
   if(count>0 && scan()!=262){fprintf(stderr,"raster %u\n",scan());ck(false,"raster");}
   ck(calls==1&&valid_video,"video");
   count++;
  }
 };
 auto checkMap=[&](int nc){
  ck(ram[0x26]==0&&ram[4]==15&&ram[5]==15,"play");ck(ram[0x7a]==(8|nc),"map");
  auto m=maps[nc];ck(ram[0]==m.owl&&ram[1]==m.h&&ram[2]==m.dir&&ram[3]==27,"spawn");
  ck(ram[0x13]==90+6*nc&&ram[0x33]==m.budget&&ram[0x36]==0,"collision / budget");
  ck((ram[0x79]|(ram[0x7b]<<8))==rng,"rng");
 };
 auto getScore=[&](){int s=0;for(int z=2;z>=0;--z){auto b=ram[0x76+z];ck((b&15)<10&&(b>>4)<10,"BCD");s=s*100+(b>>4)*10+(b&15);}return s;};
 auto waitReady=[&](){for(int r=0;;++r){if(ram[0x26]==0&&ram[8]==0&&ram[0x31]&&ram[0x2b]==0&&ram[0x2c]==0)return;ck(r<180,"ready deadline");run(0);}};
 run(0,8);run(8);run(0,3+atoi(argv[6]));run(1);run(0,20);
 current=ram[0x7a]&7;rng=ram[0x79]|(ram[0x7b]<<8);
 ck((rng&255)==((rng>>8)^255)&& (rng&7)==current,"real seed");checkMap(current);ck(getScore()==0,"start score");
 // Test-only BCD setup, NOT a natural-clear counting run.
 auto rr=const_cast<uint8_t*>(ram);
 rr[0x76]=0x98;rr[0x77]=rr[0x78]=0x99;
 ck(getScore()==999998,"diagnostic deposit");
 for(int i=1;i<=2;++i){
  auto m=maps[current];int path=0;
  for(const char* x=m.route;*x;++x){
   waitReady();run(*x=='E'?128:*x=='S'?32:*x=='W'?64:16);++path;
   ck(ram[0x33]==m.budget-path&&ram[0x7a]==8+current&&getScore()==(i==1?999998:999999),"valid move at capped score");
   run(0);
  }
  do{rng=(rng>>1)^((rng&1)?0xb400:0);}while(!(rng&7));
  auto next=(current+(rng&7))&7;ck(next!=current,"no repeat after score cap");
  waitReady();checkMap(next);ck(getScore()==999999,"saturation, not rollover");
  std::cout<<"DIAGNOSTIC seed>natural controls: "<<i<<" score="<<getScore()<<" old="<<current<<" new="<<next<<" frame="<<count<<"\n";
  current=next;
 }
 tape.close();
 state();
 return 0;
}
