"""Rerun the optional December 2025 Go comparison on your own KataGo install.
Example: python scripts/analyze_go.py /path/to/katago /path/to/model.bin.gz > rerun.csv
Original run used KataGo 1.19.0, Eigen CPU, four threads, model
kata1-b18c384nbt-s9996604416-d4316597426. Concurrent searches vary.
"""
import argparse, csv, json, subprocess, sys, tempfile
from pathlib import Path
cfg='''logToStderr = true
reportAnalysisWinratesAs = BLACK
maxVisits = 500
numAnalysisThreads = 1
numSearchThreadsPerAnalysisThread = 4
nnMaxBatchSize = 8
nnCacheSizePowerOfTwo = 16
nnMutexPoolSizePowerOfTwo = 13
nnRandomize = false
'''
def request(rules,komi,visits):
    cols='ABCDEFGHJKLMNOPQRST'
    rows=Path('evidence/go/2025.txt').read_text().splitlines()
    stones=[['B' if s=='X' else 'W',cols[x]+str(19-y)]
            for y,row in enumerate(rows) for x,s in enumerate(row) if s in 'OX']
    return dict(id=rules,initialStones=stones,moves=[],rules=rules,komi=komi,
                initialPlayer='B',boardXSize=19,boardYSize=19,maxVisits=visits,
                includeOwnership=True)
def report(w,r,req):
    for m in sorted(r['moveInfos'],key=lambda m:m['order'])[:4]:
        w.writerow([req['rules'],req['komi'],req['maxVisits'],'B',m['order']+1,
                    ' '.join(m['pv'][:6]),m['visits'],round(m['scoreLead'],4),round(m['winrate'],5)])
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('katago')
    p.add_argument('model')
    p.add_argument('--visits',type=int,default=3800)
    args=p.parse_args()
    w=csv.writer(sys.stdout)
    w.writerow('rules,komi,visits,side,rank,sequence,move_visits,estimated_lead_black,winrate_black'.split(','))
    with tempfile.TemporaryDirectory() as folder:
        config=Path(folder)/'analysis.cfg'
        config.write_text(cfg)
        cmd=[args.katago,'analysis','-model',args.model,'-config',str(config)]
        with subprocess.Popen(cmd,text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE)as process:
            for rules,komi in [('chinese',7.5),('japanese',6.5)]:
                req=request(rules,komi,args.visits)
                process.stdin.write(json.dumps(req)+'\n')
                process.stdin.flush()
                report(w,json.loads(process.stdout.readline()),req)
            process.stdin.close()
            assert process.wait()==0
if __name__=='__main__': main()
