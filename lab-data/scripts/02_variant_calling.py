"""실습 2. 가상 리seq → 정렬 → 변이 호출 (알려진 정답으로 성능 평가)"""
import numpy as np, random, json, mappy as mp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from common import *
random.seed(7); rng=np.random.default_rng(7)
full=read_fasta(GENOME)["NC_000913.3"]; REG=full[:400000]      # 0–400 kb 구간만 사용
comp=str.maketrans("ACGT","TGCA")
rc=lambda s:s.translate(comp)[::-1]
# 1) 정답 변이 심기 (SNV 250, 삽입 15, 결실 15)
truth={}
pos=sorted(int(x) for x in rng.choice(np.arange(500,len(REG)-500),size=280,replace=False))
sample=list(REG); 
snv=[];ind=[]
for i,p in enumerate(pos):
    if i<250:
        alt=random.choice([b for b in "ACGT" if b!=REG[p]]); sample[p]=alt; snv.append((p+1,REG[p],alt))
    elif i<265:
        ins="".join(random.choice("ACGT") for _ in range(random.randint(1,3))); sample[p]=REG[p]+ins; ind.append((p+1,REG[p],REG[p]+ins))
    else:
        L=random.randint(1,3); ref=REG[p:p+L+1]; sample[p]=REG[p]; 
        for k in range(1,L+1): sample[p+k]=""
        ind.append((p+1,ref,REG[p]))
sample="".join(sample)
# 2) 리드 시뮬레이션 (2x150, 삽입 300±30, 오류율 0.3%, 평균 30x)
def err(s,rate=0.003):
    s=list(s)
    for i in np.nonzero(rng.random(len(s))<rate)[0]: s[i]=random.choice("ACGT")
    return "".join(s)
cov=30; n=int(len(sample)*cov/300)
reads=[]
for k in range(n):
    fl=int(rng.normal(300,30)); st=int(rng.integers(0,len(sample)-fl))
    frag=sample[st:st+fl]
    r1=err(frag[:150]); r2=err(rc(frag)[:150]); reads.append((r1,r2))
# 3) 정렬 (minimap2 short-read preset) + 피어업
a=mp.Aligner(seq=REG,preset="sr"); L=len(REG)
cnt=np.zeros((L,6),int)  # A C G T del, ins
ins_c=collections={} ; 
from collections import defaultdict, Counter
ins=defaultdict(Counter); dele=defaultdict(Counter); depth=np.zeros(L,int); mapped=0
idx={"A":0,"C":1,"G":2,"T":3}
def add(rs,h):
    rp=h.q_st; tp=h.r_st
    for nn,op in h.cigar:
        if op in(0,7,8):
            for k in range(nn):
                b=rs[rp+k]; depth[tp+k]+=1
                if b in idx: cnt[tp+k,idx[b]]+=1
            rp+=nn; tp+=nn
        elif op==1:
            ins[tp-1][rs[rp:rp+nn]]+=1; rp+=nn
        elif op==2:
            dele[tp-1][nn]+=1
            for k in range(nn): depth[tp+k]+=1
            tp+=nn
        elif op==4: rp+=nn
tot=0
for r1,r2 in reads:
    for s in (r1,r2):
        tot+=1
        hs=[h for h in a.map(s) if h.is_primary]
        if not hs or hs[0].mapq<20: continue
        h=hs[0]; mapped+=1
        add(s if h.strand==1 else mp.revcomp(s),h)
# 4) 호출 (반수체: 대립 비율 ≥0.8, 깊이 ≥8)
calls_snv=[];calls_ind=[]
for i in range(L):
    n_=depth[i]
    if n_<8: continue
    j=int(np.argmax(cnt[i,:4])); af=cnt[i,j]/n_
    if "ACGT"[j]!=REG[i] and af>=0.8: calls_snv.append((i+1,REG[i],"ACGT"[j],int(n_),round(float(af),2)))
for i,c in ins.items():
    seq,v=c.most_common(1)[0]
    if depth[i]>=8 and v/depth[i]>=0.6: calls_ind.append((i+1,REG[i],REG[i]+seq,int(depth[i]),round(v/depth[i],2)))
for i,c in dele.items():
    nn,v=c.most_common(1)[0]
    if depth[i]>=8 and v/depth[i]>=0.6: calls_ind.append((i+1,REG[i:i+nn+1],REG[i],int(depth[i]),round(v/depth[i],2)))
T_snv={(p,r,a_) for p,r,a_ in snv}; C_snv={(p,r,a_) for p,r,a_,_,_ in calls_snv}
T_ind={(p,r,a_) for p,r,a_ in ind}; C_ind={(p,r,a_) for p,r,a_,_,_ in calls_ind}
def pr(T,C):
    tp=len(T&C); return dict(TP=tp,FP=len(C-T),FN=len(T-C),precision=round(tp/max(len(C),1),3),recall=round(tp/len(T),3))
res=dict(region_bp=L,coverage_sim=cov,reads=tot,mapped_pct=round(100*mapped/tot,2),mean_depth=round(float(depth.mean()),1),
         snv=pr(T_snv,C_snv),indel=pr(T_ind,C_ind),
         missed_snv=sorted(T_snv-C_snv)[:10],false_snv=sorted(C_snv-T_snv)[:10])
json.dump(res,open(RES+"/variant_eval.json","w"),ensure_ascii=False,indent=1)
with open(RES+"/called_variants.vcf","w") as f:
    f.write("##fileformat=VCFv4.2\n##source=lab-data/02_variant_calling.py\n##contig=<ID=NC_000913.3>\n#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\n")
    for p,r,a_,d,af in sorted(calls_snv+calls_ind): f.write(f"NC_000913.3\t{p}\t.\t{r}\t{a_}\t.\tPASS\tDP={d};AF={af}\n")
fig,ax=plt.subplots(1,3,figsize=(13,3.6))
ax[0].hist(depth,bins=60,color="#1d4e6f"); ax[0].axvline(depth.mean(),color="r",ls="--"); ax[0].set_title("깊이 분포 (평균 %.1fx)"%depth.mean()); ax[0].set_xlabel("depth")
afs=[cnt[i,int(np.argmax(cnt[i,:4]))]/depth[i] for i in range(L) if depth[i]>=8 and "ACGT"[int(np.argmax(cnt[i,:4]))]!=REG[i]]
ax[1].hist(afs,bins=40,color="#b03a2e"); ax[1].axvline(0.8,color="k",ls=":"); ax[1].set_title("비참조 대립 비율(AF)\n진짜 변이는 1.0 근처, 오류는 낮음"); ax[1].set_yscale("log")
ax[2].bar(["SNV\nprecision","SNV\nrecall","indel\nprecision","indel\nrecall"],[res["snv"]["precision"],res["snv"]["recall"],res["indel"]["precision"],res["indel"]["recall"]],color=["#3a6b4a","#3a6b4a","#8a5a1a","#8a5a1a"]); ax[2].set_ylim(0,1.05); ax[2].set_title("정답 대비 성능")
plt.tight_layout(); plt.savefig(RES+"/variant_calling.png",dpi=130)
print(json.dumps(res,ensure_ascii=False,indent=1))
