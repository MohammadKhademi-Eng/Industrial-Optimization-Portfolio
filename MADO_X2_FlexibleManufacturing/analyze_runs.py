"""Reproduces Table 2 of the paper from the per-second AnyLogic console exports (run_A_console.csv, run_B_console.csv)."""
import csv, statistics as st
def load(p):
    with open(p) as f: return [dict(t=int(r['t_s']),qa=int(r['QA']),qb=int(r['QB']),q=int(r['Q_oven']),idle=int(r['idle_agv'])) for r in csv.DictReader(f)]
A,B=load('run_A_console.csv'),load('run_B_console.csv'); H=541
A=[r for r in A if r['t']<=H]
for n,R in (('Run A (0-541 s)',A),('Run B',B)):
    q=[r['q'] for r in R]
    print(n,'peak',max(q),'mean',round(st.mean(q),1),'std',round(st.stdev(q),1),'share>=5',round(100*sum(x>=5 for x in q)/len(q),1),
          'final',q[-1],'first>=5',next(r['t'] for r in R if r['q']>=5),'maxQA',max(r['qa'] for r in R),'maxQB',max(r['qb'] for r in R),
          'noIdle%',round(100*sum(r['idle']==0 for r in R)/len(R),1))
