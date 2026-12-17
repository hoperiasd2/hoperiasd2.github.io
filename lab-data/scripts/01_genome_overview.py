"""실습 1. 세균 유전체 개요 — GC 함량, GC skew(복제원점/종결점), 유전자 밀도, 코돈 사용"""
import numpy as np, collections, json
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from common import *
g=read_fasta(GENOME)["NC_000913.3"]; N=len(g); genes=read_genes()
gc=(g.count("G")+g.count("C"))/N
cod=sum(x["end"]-x["start"]+1 for x in genes)
# GC skew
arr=np.frombuffer(g.encode(),np.uint8)
G=(arr==ord("G")).astype(int); C=(arr==ord("C")).astype(int)
skew=np.cumsum(G-C); step=1000
cum=skew[::step]; xs=np.arange(len(cum))*step/1e6
ter=int(np.argmax(cum))*step; ori=int(np.argmin(cum))*step
# window GC
w=10000; gcw=[ (G[i:i+w].sum()+C[i:i+w].sum())/w for i in range(0,N-w,w)]
# 코돈 사용 (CDS)
import gzip
cds=[];name=None
with gzip.open(os.path.join(ROOT,"data","GCF_000005845.2_ASM584v2_cds_from_genomic.fna.gz"),"rt") as f:
    for l in f:
        if l.startswith(">"): cds.append([])
        else: cds[-1].append(l.strip())
cds=["".join(c) for c in cds]
cc=collections.Counter()
for s in cds:
    for i in range(0,len(s)-2,3): cc[s[i:i+3]]+=1
tot=sum(cc.values())
gc3=sum(v for k,v in cc.items() if k[2] in "GC")/tot
# 가닥 편향: 복제 방향(ori->ter 우측/좌측 복제 가닥)과 유전자 방향
lead=0;lag=0
for x in genes:
    mid=(x["start"]+x["end"])//2
    right=ori<mid<ter if ori<ter else (mid>ori or mid<ter)
    leading=(x["strand"]=="+")==bool(right)
    lead+=leading; lag+=not leading
stats=dict(length=N,gc_pct=round(100*gc,2),cds=len(genes),coding_pct=round(100*cod/N,1),mean_gene_len=round(cod/len(genes)),
 gc3_pct=round(100*gc3,1),ori_est=ori,ter_est=ter,genes_leading_pct=round(100*lead/(lead+lag),1),
 top_codons=cc.most_common(5), rarest=[k for k,v in sorted(cc.items(),key=lambda kv:kv[1])[:5] if k not in("TAA","TAG","TGA")])
json.dump(stats,open(RES+"/genome_stats.json","w"),ensure_ascii=False,indent=1)
fig,ax=plt.subplots(3,1,figsize=(10,8.2))
ax[0].plot(xs,cum,color="#1d4e6f"); ax[0].axvline(ori/1e6,color="#b03a2e",ls="--"); ax[0].axvline(ter/1e6,color="#3a6b4a",ls="--")
ax[0].set_title(f"누적 GC skew (G−C): 최저점≈복제원점 {ori/1e6:.2f} Mb, 최고점≈종결 {ter/1e6:.2f} Mb",fontsize=10,loc="left")
ax[1].plot(np.arange(len(gcw))*w/1e6,np.array(gcw)*100,color="#8a5a1a",lw=.8); ax[1].axhline(gc*100,color="gray",ls=":")
ax[1].set_title("10 kb 창 GC 함량 (%)",fontsize=10,loc="left"); ax[1].set_ylim(40,62)
dens=np.zeros(N//50000+1)
for x in genes: dens[x["start"]//50000]+=x["end"]-x["start"]
ax[2].bar(np.arange(len(dens))*0.05,dens/50000*100,width=0.05,color="#3a6b4a"); ax[2].set_ylim(50,100)
ax[2].set_title("50 kb 창 코딩 밀도 (%)",fontsize=10,loc="left"); ax[2].set_xlabel("위치 (Mb)")
plt.tight_layout(); plt.savefig(RES+"/genome_overview.png",dpi=130)
# 코돈 GC3 vs 유전자 길이 간단 분포
print(json.dumps(stats,ensure_ascii=False,indent=1))
