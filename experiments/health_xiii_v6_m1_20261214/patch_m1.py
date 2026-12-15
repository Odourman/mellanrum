#!/usr/bin/env python3
"""Deterministic derivative patch, only 20 ScoreV1 values, original design unchanged."""
from pathlib import Path
import sys
p=Path(sys.argv[1])
s=p.read_bytes()
a,b=s.split(b'ScoreV1:\n')
t,c=b.split(b'ScoreR1:')
assert t.count(b'$02')==20
p.write_bytes(a+b'ScoreV1:\n'+t.replace(b'$02',b'$01')+b'ScoreR1:'+c)
