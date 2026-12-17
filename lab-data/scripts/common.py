import gzip, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENOME=os.path.join(ROOT,"..","GCF_000005845.2_ASM584v2_genomic.fna.gz")
GFF=os.path.join(ROOT,"data","GCF_000005845.2_ASM584v2_genomic.gff.gz")
RES=os.path.join(ROOT,"results")
def read_fasta(path):
    seqs={};name=None
    with gzip.open(path,"rt") as f:
        for l in f:
            if l.startswith(">"): name=l[1:].split()[0]; seqs[name]=[]
            else: seqs[name].append(l.strip())
    return {k:"".join(v).upper() for k,v in seqs.items()}
def read_genes(gff=GFF):
    out=[]
    with gzip.open(gff,"rt") as f:
        for l in f:
            if l.startswith("#"): continue
            p=l.rstrip("\n").split("\t")
            if len(p)<9 or p[2]!="CDS": continue
            at=dict(kv.split("=",1) for kv in p[8].split(";") if "=" in kv)
            out.append(dict(start=int(p[3]),end=int(p[4]),strand=p[6],name=at.get("gene",""),locus=at.get("locus_tag",""),product=at.get("product","")))
    return out
import matplotlib
matplotlib.rcParams["font.family"]=["WenQuanYi Zen Hei","DejaVu Sans"]
matplotlib.rcParams["axes.unicode_minus"]=False
