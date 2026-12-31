"""ratio.py <run folder>...: LDOS integrated over the cell divided by the DOS"""
import glob,re,sys
num=lambda f:[list(map(float,l.split()[:2])) for l in open(f,errors="ignore").read().split("\n")[1:] if l.strip()]
for d in sys.argv[1:]:
    F=glob.glob(d+"/LDOS_SCF_at_x*"); out=open(d+"/run.out",errors="ignore").read()
    if not F: print(d,"no LDOS files yet"); continue
    area=float(re.search(r"CELL\| Volume \[angstrom\^3\]:\s+([\d.]+)",out).group(1))/float(re.findall(r"CELL\| Vector c.*?\|c\| =\s+([\d.]+)",out)[0])
    L=[num(f) for f in F]; I=[area*sum(l[i][1] for l in L)/len(L) for i in range(len(L[0]))]; D=num(d+"/DOS_PDOS_SCF.out")
    if len(sys.argv)==2: open(d.rstrip("/")+".txt","w").writelines(f"{D[i][0]:.3f} {D[i][1]:.5f} {I[i]:.5f}\n" for i in range(len(I)))
    print(d,len(F),"files; LDOS/DOS:",*[f"{D[i][0]:.2f}:{I[i]/D[i][1]:.4f}" for i in range(len(I)) if D[i][1]>1], "time",*re.findall(r"^ CP2K  .*?([\d.]+)$",out,re.M))
