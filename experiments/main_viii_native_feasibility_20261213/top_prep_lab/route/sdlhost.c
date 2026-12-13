#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdint.h>
typedef struct {uint32_t format; int w,h,refresh_rate; void *driverdata;} Mode;
int SDL_GetDisplayDPI(int i,float*d,float*h,float*v){int (*f)(int,float*,float*,float*)=dlsym(RTLD_NEXT,"SDL_GetDisplayDPI");int r=f(i,d,h,v);if(r!=0){if(d)*d=96;if(h)*h=96;if(v)*v=96;return 0;}return r;}
int SDL_GetCurrentDisplayMode(int i,Mode*m){int (*f)(int,Mode*)=dlsym(RTLD_NEXT,"SDL_GetCurrentDisplayMode");int r=f(i,m);if(!r&&!m->refresh_rate)m->refresh_rate=60;return r;}
int SDL_GetDesktopDisplayMode(int i,Mode*m){int (*f)(int,Mode*)=dlsym(RTLD_NEXT,"SDL_GetDesktopDisplayMode");int r=f(i,m);if(!r&&!m->refresh_rate)m->refresh_rate=60;return r;}
