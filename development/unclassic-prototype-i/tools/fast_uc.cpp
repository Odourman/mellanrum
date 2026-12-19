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
int main(int argc,char**argv){if(argc!=5)return 2;lib=dlopen(argv[1],RTLD_NOW);if(!lib){fprintf(stderr,"%s\n",dlerror());return 2;}auto rom=read(argv[2]);auto tape=read(argv[3]);if(rom.size()!=16384)return 3;
sym<void(*)(bool(*)(unsigned,void*))>("retro_set_environment")(env);sym<void(*)(void(*)(const void*,unsigned,unsigned,size_t))>("retro_set_video_refresh")(video);sym<void(*)(void(*)(int16_t,int16_t))>("retro_set_audio_sample")(sample);sym<void(*)(size_t(*)(const int16_t*,size_t))>("retro_set_audio_sample_batch")(batch);sym<void(*)(void(*)())>("retro_set_input_poll")(poll);sym<void(*)(int16_t(*)(unsigned,unsigned,unsigned,unsigned))>("retro_set_input_state")(inputs);sym<void(*)()>("retro_init")();sym<void(*)(unsigned,unsigned)>("retro_set_controller_port_device")(0,1);Game g{argv[2],rom.data(),rom.size(),nullptr};if(!sym<bool(*)(const Game*)>("retro_load_game")(&g))return 3;auto ram=(const uint8_t*)sym<void*(*)(unsigned)>("retro_get_memory_data")(2);if(!ram||sym<size_t(*)(unsigned)>("retro_get_memory_size")(2)<128)return 3;auto tick=sym<void(*)()>("retro_run");auto scan=sym<unsigned(*)()>("retro_health_scanlines");auto stack=sym<unsigned(*)()>("health_minpush");FILE*out=fopen(argv[4],"wb");if(!out)return 3;unsigned bad=0;uint64_t total=0;uint8_t row[136];for(size_t i=0;i<tape.size();i++){input=tape[i];calls=0;valid_video=false;samples=0;tick();unsigned lines=scan();memcpy(row,ram,128);row[128]=lines&255;row[129]=lines>>8;auto s=stack();row[130]=s&255;row[131]=s>>8;row[132]=samples&255;row[133]=(samples>>8)&255;row[134]=calls;row[135]=valid_video;fwrite(row,1,sizeof(row),out);total+=samples;if((i>0&&lines!=262)||calls!=1||!valid_video){fprintf(stderr,"BAD frame %zu raster %u callbacks %u video %d\n",i,lines,calls,valid_video);bad++;break;}if((i+1)%100000==0)fprintf(stderr,"%zu frames\n",i+1);}fclose(out);std::cout<<"tape="<<tape.size()<<" bad="<<bad<<" samples="<<total<<"\n";return bad?4:0;}
