/* Exact cycle accounting for the reachable instruction subset of the bank1 Command and OwlDone paths.
   No TIA/RIOT emulation. Enumerates a conservative superset of legal coordinates. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
uint8_t rom[4096], m[256], A,X,Y,SP,N,Z,C,V; uint16_t PC; int cyc, count;
uint8_t rd(uint16_t a){if(a>=0xf000)return rom[a&4095];if((a&0xff)>=0x80 && a<0x200)return m[a&255];fprintf(stderr,"unsupported read %04x pc %04x\n",a,PC);exit(1);}
void wr(uint16_t a,uint8_t v){if((a&255)>=0x80&&a<0x200)m[a&255]=v;else{fprintf(stderr,"unsupported write %04x\n",a);exit(1);}}
uint8_t f(){return rd(PC++);} uint16_t fw(){uint8_t a=f();return a|(f()<<8);} void nz(uint8_t v){N=v>>7;Z=(v==0);} void cmp(uint8_t a,uint8_t b){C=a>=b;nz(a-b);}void adc(uint8_t v){uint16_t t=A+v+C;V=((~(A^v)&(A^t)&128)!=0);A=t;C=t>>8;nz(A);}void sbc(uint8_t v){adc(~v);}void branch(int b){int8_t d=f();cyc+=2;if(b){uint16_t p=PC;PC+=d;cyc+=1+(p>>8!=PC>>8);}}uint16_t ax(uint8_t x){uint16_t a=fw();cyc+=(a>>8!=(a+x)>>8);return a+x;}
void step(){uint8_t o=f(),v;uint16_t a;count++;switch(o){
case 0xa9:A=f();nz(A);cyc+=2;break;case 0xa5:A=rd(f());nz(A);cyc+=3;break;case 0xb5:A=rd((uint8_t)(f()+X));nz(A);cyc+=4;break;case 0xad:A=rd(fw());nz(A);cyc+=4;break;case 0xbd:A=rd(ax(X));nz(A);cyc+=4;break;case 0xb9:A=rd(ax(Y));nz(A);cyc+=4;break;
case 0xa2:X=f();nz(X);cyc+=2;break;case 0xa6:X=rd(f());nz(X);cyc+=3;break;case 0xae:X=rd(fw());nz(X);cyc+=4;break;case 0xa0:Y=f();nz(Y);cyc+=2;break;case 0xa4:Y=rd(f());nz(Y);cyc+=3;break;
case 0x85:wr(f(),A);cyc+=3;break;case 0x86:wr(f(),X);cyc+=3;break;case 0x84:wr(f(),Y);cyc+=3;break;case 0x8d:wr(fw(),A);cyc+=4;break;case 0x95:wr((uint8_t)(f()+X),A);cyc+=4;break;
case 0x29:A&=f();nz(A);cyc+=2;break;case 0x25:A&=rd(f());nz(A);cyc+=3;break;case 0x09:A|=f();nz(A);cyc+=2;break;case 0x05:A|=rd(f());nz(A);cyc+=3;break;
case 0xc9:cmp(A,f());cyc+=2;break;case 0xc5:cmp(A,rd(f()));cyc+=3;break;case 0xdd:cmp(A,rd(ax(X)));cyc+=4;break;case 0xe0:cmp(X,f());cyc+=2;break;case 0xe4:cmp(X,rd(f()));cyc+=3;break;case 0xc0:cmp(Y,f());cyc+=2;break;case 0xc4:cmp(Y,rd(f()));cyc+=3;break;
case 0x18:C=0;cyc+=2;break;case 0x38:C=1;cyc+=2;break;case 0x65:adc(rd(f()));cyc+=3;break;case 0x69:adc(f());cyc+=2;break;case 0x7d:adc(rd(ax(X)));cyc+=4;break;case 0xe9:sbc(f());cyc+=2;break;case 0xe5:sbc(rd(f()));cyc+=3;break;
case 0x4a:C=A&1;A>>=1;nz(A);cyc+=2;break;case 0x0a:C=A>>7;A<<=1;nz(A);cyc+=2;break;case 0xaa:X=A;nz(X);cyc+=2;break;case 0x8a:A=X;nz(A);cyc+=2;break;case 0xa8:Y=A;nz(Y);cyc+=2;break;case 0x98:A=Y;nz(A);cyc+=2;break;case 0xe8:X++;nz(X);cyc+=2;break;case 0xca:X--;nz(X);cyc+=2;break;case 0xc8:Y++;nz(Y);cyc+=2;break;case 0x88:Y--;nz(Y);cyc+=2;break;
case 0xe6:a=f();v=rd(a)+1;wr(a,v);nz(v);cyc+=5;break;case 0xc6:a=f();v=rd(a)-1;wr(a,v);nz(v);cyc+=5;break;
case 0xd0:branch(!Z);break;case 0xf0:branch(Z);break;case 0x90:branch(!C);break;case 0xb0:branch(C);break;case 0x10:branch(!N);break;case 0x30:branch(N);break;case 0x50:branch(!V);break;case 0x70:branch(V);break;
case 0x4c:PC=fw();cyc+=3;break;case 0x20:a=fw();v=(PC-1)>>8;wr(0x100+SP--,v);wr(0x100+SP--,(PC-1)&255);PC=a;cyc+=6;break;case 0x60:a=rd(0x100+(++SP));a|=rd(0x100+(++SP))<<8;PC=a+1;cyc+=6;break;
case 0xea:cyc+=2;break;
default:fprintf(stderr,"unsupported opcode %02x PC %04x\n",o,PC-1);exit(1);}}
int run(int start,int stop,int map,int owl,int shade,int heading,int direction,int event,int oldheading){memset(m,0,sizeof m);A=Y=N=Z=C=V=0;X=direction;SP=255;PC=start;cyc=count=0;m[0x84]=map;m[0x85]=map;m[0x93]=map*6;m[0x80]=m[0x97]=owl;m[0x81]=m[0x98]=shade;m[0x82]=m[0x99]=heading;m[0x96]=oldheading;m[0x95]=shade;m[0xad]=event?1:0;m[0xae]=event==1?1:event==2?5:0;m[0x88]=start==0?0:1;while(PC!=stop){step();if(count>1000){fprintf(stderr,"runaway %04x\n",PC);exit(1);}}if(SP!=255){fprintf(stderr,"stack mismatch\n");exit(1);}return cyc;}
int main(int argc,char**argv){if(argc!=5)return 1;FILE*f=fopen(argv[1],"rb");fseek(f,4096,SEEK_SET);if(fread(rom,1,4096,f)!=4096)return 1;fclose(f);int cmd=strtol(argv[2],0,16),owlDone=strtol(argv[3],0,16),stop=strtol(argv[4],0,16);long long n1=0,n2=0;int max1=0,max2=0, w1[6],w2[5];for(int i=0;i<15;i++)for(int o=0;o<48;o++)for(int s=0;s<48;s++)for(int h=0;h<4;h++){
 for(int d=0;d<4;d++)for(int e=0;e<3;e++){int v=run(cmd,stop,i,o,s,h,d,e,h);n1++;if(v>max1){max1=v;int w[]={i,o,s,h,d,e};memcpy(w1,w,sizeof w);}}
 for(int old=0;old<4;old++){int v=run(owlDone,stop,i,o,s,h,0,0,old);n2++;if(v>max2){max2=v;int w[]={i,o,s,h,old};memcpy(w2,w,sizeof w);}}
 }printf("{\"command\":{\"cases\":%lld,\"max\":%d,\"witness\":[%d,%d,%d,%d,%d,%d]},\"owl_done\":{\"cases\":%lld,\"max\":%d,\"witness\":[%d,%d,%d,%d,%d]}}\n",n1,max1,w1[0],w1[1],w1[2],w1[3],w1[4],w1[5],n2,max2,w2[0],w2[1],w2[2],w2[3],w2[4]);}
