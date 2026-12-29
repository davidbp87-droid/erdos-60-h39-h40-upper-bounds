#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
int n,E; uint64_t adj[64]; int edges[4096][2], non[4096][2], nedge, nnon;
uint64_t rngs;
uint64_t rnd(){rngs^=rngs<<13;rngs^=rngs>>7;rngs^=rngs<<17;return rngs;}
int paths3(int x,int y){int cnt=0;uint64_t Ax=adj[x]&~(1ULL<<y),Ay=adj[y]&~(1ULL<<x);
 while(Ax){int a=__builtin_ctzll(Ax);Ax&=Ax-1;cnt+=__builtin_popcountll(adj[a]&Ay);}return cnt;}
int c4count(){int s=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int c=__builtin_popcountll(adj[i]&adj[j]);s+=c*(c-1)/2;}return s/2;}
int main(int argc,char**argv){n=atoi(argv[1]);E=atoi(argv[2]);double secs=atof(argv[3]);rngs=atol(argv[4])*2654435761ULL+1;
 int pairs[4096][2],np=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){pairs[np][0]=i;pairs[np][1]=j;np++;}
 int best=1e9,bestedges[4096][2];double t0=clock()/(double)CLOCKS_PER_SEC;int restart=0;
 while(clock()/(double)CLOCKS_PER_SEC-t0<secs){restart++;
  // shuffle pairs, first E edges
  for(int i=np-1;i>0;i--){int j=rnd()%(i+1);int a=pairs[i][0],b=pairs[i][1];pairs[i][0]=pairs[j][0];pairs[i][1]=pairs[j][1];pairs[j][0]=a;pairs[j][1]=b;}
  memset(adj,0,sizeof adj);nedge=E;nnon=np-E;
  for(int i=0;i<E;i++){edges[i][0]=pairs[i][0];edges[i][1]=pairs[i][1];adj[pairs[i][0]]|=1ULL<<pairs[i][1];adj[pairs[i][1]]|=1ULL<<pairs[i][0];}
  for(int i=0;i<nnon;i++){non[i][0]=pairs[E+i][0];non[i][1]=pairs[E+i][1];}
  int cur=c4count();long maxit=argc>5?atol(argv[5]):3000000;
  for(long it=0;it<maxit;it++){if((it&0x3FFFF)==0&&clock()/(double)CLOCKS_PER_SEC-t0>=secs)break;
   double T0=argc>6?atof(argv[6]):1.8;double T=0.01+T0*(1-(double)it/maxit);
   int ei=rnd()%nedge,fi=rnd()%nnon;int ex=edges[ei][0],ey=edges[ei][1],fx=non[fi][0],fy=non[fi][1];
   int d1=paths3(ex,ey);adj[ex]&=~(1ULL<<ey);adj[ey]&=~(1ULL<<ex);int d2=paths3(fx,fy);int delta=d2-d1;
   if(delta<=0||(rnd()%1000000)/1e6<exp(-delta/T)){
    edges[ei][0]=fx;edges[ei][1]=fy;non[fi][0]=ex;non[fi][1]=ey;adj[fx]|=1ULL<<fy;adj[fy]|=1ULL<<fx;cur+=delta;
    if(cur<best){best=cur;memcpy(bestedges,edges,sizeof edges);printf("best %d %d %d restart %d it %ld\n",n,E,best,restart,it);fflush(stdout);
     char fn[64],tmp[80];snprintf(fn,64,"anneal-%d-%d.json",n,E);snprintf(tmp,80,"%s.tmp",fn);FILE*f=fopen(tmp,"w");
     fprintf(f,"{\"n\":%d,\"E\":%d,\"c4\":%d,\"edges\":[",n,E,best);
     // sort copy simple bubble
     int be[4096][2];memcpy(be,bestedges,sizeof be);
     for(int i=0;i<E;i++)for(int j=i+1;j<E;j++)if(be[j][0]<be[i][0]||(be[j][0]==be[i][0]&&be[j][1]<be[i][1])){int a=be[i][0],b=be[i][1];be[i][0]=be[j][0];be[i][1]=be[j][1];be[j][0]=a;be[j][1]=b;}
     for(int i=0;i<E;i++)fprintf(f,"%s[%d,%d]",i?",":"",be[i][0],be[i][1]);
     fprintf(f,"]}");fclose(f);rename(tmp,fn);
     if(best<=2){printf("FOUND\n");return 0;}}
   }else{adj[ex]|=1ULL<<ey;adj[ey]|=1ULL<<ex;}
  }}
 printf("done best %d restarts %d\n",best,restart);return 0;}
