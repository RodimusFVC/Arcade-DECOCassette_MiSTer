#!/usr/bin/env python3
"""hs_clusters.py <tools dir> <frames after entry> set...  Per-cluster detail for DECO hiscore ranges: reuse tools/hs_measure.py's MAME tap, report per write cluster after
entry: frames, distinct bytes written / table bytes, and whether every range's start/end sentinel holds after it."""
import sys, subprocess, tempfile
from pathlib import Path
sys.path.insert(0, sys.argv[1]); import hs_measure as H
after = int(sys.argv[2])
hs = H.parse_hiscores()
for name in sys.argv[3:]:
    lines = hs.get(name)
    if not lines: print(f"{name}: no entry"); continue
    rng = [(int(l.split(",")[2],16), int(l.split(",")[3],16), int(l.split(",")[4],16), int(l.split(",")[5],16)) for l in lines]
    with tempfile.TemporaryDirectory() as tmp:
        lua = Path(tmp)/"t.lua"; lua.write_text(H.LUA % (", ".join(f"{{{a}, {n}}}" for a,n,_,_ in rng), after))
        r = subprocess.run([H.MAME, name, "-rompath", str(H.ROMS), "-video","none","-sound","none","-nothrottle","-noplugins",
            "-cfg_directory",f"{tmp}/cfg","-nvram_directory",f"{tmp}/nv","-snapshot_directory",f"{tmp}/snap",
            "-autoboot_script",str(lua)], capture_output=True, text=True, timeout=1800)
    entry=None; W=[]
    for ln in r.stdout.splitlines():
        p=ln.split()
        if p and p[0]=="E": entry=int(p[1])
        elif p and p[0]=="W": W.append((int(p[1]),int(p[2],16),int(p[3],16)))
    if entry is None: print(f"{name}: NO ENTRY"); continue
    mem={}
    for f,a,d in W:
        if f<entry: mem[a]=d
    post=[(f-entry,a,d) for f,a,d in W if f>=entry]
    total=sum(n for _,n,_,_ in rng)
    out=[]; i=0
    while i<len(post):
        j=i
        while j+1<len(post) and post[j+1][0]-post[j][0]<=H.GAP: j+=1
        seg=post[i:j+1]
        for f,a,d in seg: mem[a]=d
        ok=all(mem.get(a)==s and mem.get(a+n-1)==e for a,n,s,e in rng)
        out.append(f"+{seg[0][0]}-{seg[-1][0]}: {len({a for _,a,_ in seg})}/{total} B, {len(seg)} wr, sentinels {'OK' if ok else 'no'}")
        i=j+1
    print(f"{name} (entry f{entry}, ranges {[(hex(a),n,hex(s),hex(e)) for a,n,s,e in rng]}):\n   " + ("\n   ".join(out) or "no writes after entry"), flush=True)
