"""Return the context of names and thematic phrases in local finding aids."""
import re,sys
from pathlib import Path
arg=sys.argv[1]
pat=re.compile(sys.argv[2],re.I)
length=int(sys.argv[3]) if len(sys.argv)>3 else 130
for folder in arg.split(','):
 for f in sorted(Path('.research/'+folder).glob('*.txt')):
    s=' '.join(f.read_text().split())
    last=0
    for x in pat.finditer(s):
        if x.start()<last:continue
        print(f.stem, s[max(0,x.start()-length):x.end()+length])
        last=x.end()+length
