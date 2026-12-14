from pathlib import Path
import hashlib,sys,shutil
base=Path(sys.argv[1]); dest=Path(sys.argv[2]); variant=sys.argv[3]
b=(base/'r3.bin').read_bytes(); assert len(b)==16384 and hashlib.sha256(b).hexdigest()=='74a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390'
assert b[0x2c64:0x2f93]==b'\xff'*815
patterns={'CANARY_A':bytes([0xa5])*815,'CANARY_B':bytes((i*73+19)%255 for i in range(815))}
expected={'CANARY_A':'b54536ce58c003c5055668235fa5c5d29e790262d2e666caf9943447cc79f44e','CANARY_B':'04ada113c96278ce1d67f8aa111e13d356767e44d748bdd2e7a0f945e0d0b9aa'}
a=b[:0x2c64]+patterns[variant]+b[0x2f93:]; assert len(a)==16384 and hashlib.sha256(a).hexdigest()==expected[variant]
shutil.copytree(base,dest); (dest/'r3.bin').write_bytes(a)
print(variant,expected[variant],sum(x!=y for x,y in zip(a,b)))
