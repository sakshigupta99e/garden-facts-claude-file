// rasterize triangles: input file of floats per vertex: sx sy depth r g b my ; then int triangles. output RGBA float buffer
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){
  if(argc<4)return 1; int W=atoi(argv[2]),H=atoi(argv[3]); float WL=atof(argv[4]);
  FILE*f=fopen(argv[1],"rb"); int nv,nt; fread(&nv,4,1,f); fread(&nt,4,1,f);
  float*v=malloc(sizeof(float)*7*nv); fread(v,4,7*nv,f); int*t=malloc(4*3*nt); fread(t,4,3*nt,f); fclose(f);
  float*z=malloc(4*W*H); unsigned char*o=calloc(W*H*4,1); for(int i=0;i<W*H;i++)z[i]=1e9;
  for(int k=0;k<nt;k++){float*A=v+7*t[3*k],*B=v+7*t[3*k+1],*C=v+7*t[3*k+2];
    float area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]); if(fabsf(area)<1e-9)continue;
    int x0=(int)floorf(fminf(A[0],fminf(B[0],C[0]))),x1=(int)ceilf(fmaxf(A[0],fmaxf(B[0],C[0])));
    int y0=(int)floorf(fminf(A[1],fminf(B[1],C[1]))),y1=(int)ceilf(fmaxf(A[1],fmaxf(B[1],C[1])));
    if(x0<0)x0=0;if(y0<0)y0=0;if(x1>W-1)x1=W-1;if(y1>H-1)y1=H-1;
    for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f;
      float w0=((B[0]-px)*(C[1]-py)-(B[1]-py)*(C[0]-px))/area,w1=((C[0]-px)*(A[1]-py)-(C[1]-py)*(A[0]-px))/area,w2=1-w0-w1;
      if(w0<0||w1<0||w2<0)continue; float d=w0*A[2]+w1*B[2]+w2*C[2]; int i=y*W+x; if(d>=z[i])continue;
      float my=w0*A[6]+w1*B[6]+w2*C[6]; if(my<WL)continue; z[i]=d;
      for(int c=0;c<3;c++){float val=w0*A[3+c]+w1*B[3+c]+w2*C[3+c];if(val<0)val=0;if(val>255)val=255;o[i*4+c]=(unsigned char)val;} o[i*4+3]=255;}}
  fwrite(o,1,W*H*4,stdout); return 0;}
