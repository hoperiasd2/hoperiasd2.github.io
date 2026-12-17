"""실습 3. 가상 RNA-seq 차등발현(DE) 분석 — 정상(대조) vs 처리, 기능군 농축"""
import numpy as np, json, re
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from common import *
rng=np.random.default_rng(11)
genes=read_genes(); genes=[g for g in genes if g["locus"]]
n=len(genes); ln=np.array([g["end"]-g["start"]+1 for g in genes])
fam=lambda nm: re.sub(r"[A-Z0-9]+$","",nm) if nm else ""
names=[g["name"] for g in genes]
# 이야기: 영양 풍부 → 성장↑ (리보솜 rpl/rps/rpm, ATP 합성 atp, NADH nuo 상승) / 운동성·화학주성(flg/fli/flh/mot/che)↓
up=[i for i,nm in enumerate(names) if re.match(r"^(rpl|rps|rpm|atp|nuo)",nm)]
down=[i for i,nm in enumerate(names) if re.match(r"^(flg|fli|flh|mot|che)",nm)]
rest=[i for i in range(n) if i not in set(up+down)]
rand_de=set(rng.choice(rest,size=200,replace=False).tolist())
lfc=np.zeros(n)
for i in up: lfc[i]=rng.uniform(0.8,2.0)
for i in down: lfc[i]=-rng.uniform(1.0,2.5)
for i in rand_de: lfc[i]=rng.choice([-1,1])*rng.uniform(1.0,2.0)
truth=lfc!=0
# 기저 발현: 로그정규, 길이 비례
base=np.exp(rng.normal(np.log(60),1.3,n))*ln/1000
groups=["ctrl"]*4+["trt"]*4
libsize=rng.uniform(0.8,1.25,8)*1.0
mu=np.zeros((n,8))
for j,gp in enumerate(groups):
    mu[:,j]=base*libsize[j]*(2**lfc if gp=="trt" else 1)
disp=0.03+1.0/np.sqrt(np.maximum(base,1))*0.5*0.3          # 낮게 발현될수록 변동 큼 (NB 분산)
r=1/disp
counts=rng.negative_binomial(r[:,None],r[:,None]/(r[:,None]+mu))
# 정규화 (median-of-ratios, DESeq2 방식)
logc=np.log(np.where(counts>0,counts,np.nan)); ref=np.nanmean(logc,axis=1)
ok=np.isfinite(ref)
sf=np.exp(np.nanmedian(logc[ok]-ref[ok,None],axis=0))
norm=counts/sf
keep=counts.sum(1)>=10
ln_=np.log2(norm+1)
c=ln_[:,:4]; t=ln_[:,4:]
tt=stats.ttest_ind(t,c,axis=1,equal_var=False)
pv=np.where(keep,tt.pvalue,np.nan); l2=t.mean(1)-c.mean(1)
# BH
def bh(p):
    p=np.array(p); o=np.argsort(np.where(np.isnan(p),2,p)); m=np.isfinite(p).sum()
    q=np.full(len(p),np.nan); prev=1
    for rank,i in reversed(list(enumerate(o[:m],1))):
        prev=min(prev,p[i]*m/rank); q[i]=prev
    return q
q=bh(pv)
sig=(q<0.05)&(np.abs(l2)>=0.58)
tp=int((sig&truth).sum()); fp=int((sig&~truth).sum()); fn=int((~sig&truth&keep).sum())
# 기능군 농축(유전자 이름 접두 패밀리) Fisher
fams={}
for i,nm in enumerate(names):
    f=fam(nm)
    if f and len(f)>=2: fams.setdefault(f,[]).append(i)
enr=[]
S=set(np.nonzero(sig&(l2>0))[0]); D=set(np.nonzero(sig&(l2<0))[0])
for f,idx in fams.items():
    if len(idx)<4: continue
    for lab,SET in (("up",S),("down",D)):
        a=len(SET&set(idx)); b=len(SET)-a; c_=len(idx)-a; d=n-len(idx)-b
        if a>=3: enr.append((f,lab,len(idx),a,stats.fisher_exact([[a,b],[c_,d]],alternative="greater")[1]))
enr.sort(key=lambda x:x[4])
res=dict(genes=n,tested=int(keep.sum()),planted_DE=int(truth.sum()),significant=int(sig.sum()),TP=tp,FP=fp,FN=fn,
   precision=round(tp/max(tp+fp,1),3),recall=round(tp/(tp+fn),3),size_factors=[round(x,2) for x in sf],
   top_enriched=[dict(family=f,direction=lab,family_size=sz,hits=a,p=float(f"{p:.2e}")) for f,lab,sz,a,p in enr[:8]])
json.dump(res,open(RES+"/rnaseq_eval.json","w"),ensure_ascii=False,indent=1)
with open(RES+"/de_results.tsv","w") as f:
    f.write("locus\tgene\tlog2FC\tp_value\tFDR\tsignificant\tplanted\n")
    for i,g in enumerate(genes):
        if keep[i]: f.write(f"{g['locus']}\t{g['name']}\t{l2[i]:.3f}\t{pv[i]:.3e}\t{q[i]:.3e}\t{int(sig[i])}\t{int(truth[i])}\n")
np.savetxt(RES+"/counts_matrix.tsv",counts,fmt="%d",delimiter="\t",header="\t".join(f"{gp}{k%4+1}" for k,gp in enumerate(groups)),comments="")
fig,ax=plt.subplots(2,2,figsize=(11,8.4))
col=np.where(sig&(l2>0),"#b03a2e",np.where(sig&(l2<0),"#1d4e6f","#b9c2cb"))
ax[0,0].scatter(l2[keep],-np.log10(pv[keep]),c=col[keep],s=6); ax[0,0].axvline(.58,ls=":",c="gray"); ax[0,0].axvline(-.58,ls=":",c="gray")
ax[0,0].set_title("화산 그림 (빨강 ↑ / 파랑 ↓, FDR<0.05 & |log2FC|≥0.58)",fontsize=9,loc="left"); ax[0,0].set_xlabel("log2 FC"); ax[0,0].set_ylabel("-log10 p")
ma=ln_.mean(1)
ax[0,1].scatter(ma[keep],l2[keep],c=col[keep],s=6); ax[0,1].axhline(0,c="k",lw=.6); ax[0,1].set_title("MA 그림",fontsize=9,loc="left"); ax[0,1].set_xlabel("평균 log2 발현"); ax[0,1].set_ylabel("log2 FC")
pc=PCA(2).fit_transform((ln_[keep]-ln_[keep].mean(1,keepdims=True)).T)
for j,gp in enumerate(groups): ax[1,0].scatter(pc[j,0],pc[j,1],c="#1d4e6f" if gp=="ctrl" else "#b03a2e",s=70)
for j in range(8): ax[1,0].annotate(f"{groups[j]}{j%4+1}",(pc[j,0],pc[j,1]),fontsize=8,xytext=(4,4),textcoords="offset points")
ax[1,0].set_title("PCA (샘플 간 거리: 처리 vs 대조 분리)",fontsize=9,loc="left")
top=np.argsort(np.where(np.isnan(q),9,q))[:40]
H=ln_[top]-ln_[top].mean(1,keepdims=True)
im=ax[1,1].imshow(H,aspect="auto",cmap="RdBu_r",vmin=-2,vmax=2); ax[1,1].set_xticks(range(8)); ax[1,1].set_xticklabels([f"{g}{k%4+1}" for k,g in enumerate(groups)],fontsize=7,rotation=45)
ax[1,1].set_yticks(range(40)); ax[1,1].set_yticklabels([names[i] or genes[i]["locus"] for i in top],fontsize=5.5); ax[1,1].set_title("상위 40개 유전자 히트맵",fontsize=9,loc="left")
plt.tight_layout(); plt.savefig(RES+"/rnaseq_de.png",dpi=130)
print(json.dumps(res,ensure_ascii=False,indent=1))
