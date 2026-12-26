#!/usr/bin/env python3
"""Regenerate into a temp copy and compare; then run independent checks on data files."""
import os, sys, subprocess, shutil, tempfile, hashlib, csv, glob
root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
tmp = tempfile.mkdtemp(); shutil.copytree(root, tmp+"/r"); subprocess.run([sys.executable, tmp+"/r/tools/generate.py"], check=True, capture_output=True)
def digest(base):
    h = {}
    for p in sorted(glob.glob(base+"/exercises/**/*", recursive=True)):
        if os.path.isfile(p): h[os.path.relpath(p, base)] = hashlib.sha256(open(p,"rb").read()).hexdigest()
    return h
a, b = digest(root), digest(tmp+"/r")
assert a == b, "generated files differ from regeneration (not deterministic or hand-edited)"
fails = 0
def check(c, m):
    global fails
    if not c: fails += 1; print("FAIL", m)
rows = list(csv.DictReader(open(root+"/exercises/P01/data.csv")))
check(len(rows) == 200 and sum(r["kind"]=="urgent" for r in rows) == 40, "P01 size")
rows = list(csv.DictReader(open(root+"/exercises/P02/data.csv"))); check(len(rows) == 300, "P02 size")
rows = list(csv.DictReader(open(root+"/exercises/P04/data.csv"))); check(len(rows) == 32, "P04 size")
for p in sorted(glob.glob(root+"/exercises/P0*")):
    for f in ("README.md","SOLUTION.md","data.csv","worksheet.csv"):
        check(os.path.exists(p+"/"+f), p+" missing "+f)
    check("synthetic" in open(p+"/README.md").read(), p+" lacks synthetic note")
    for f in glob.glob(p+"/*.md")+glob.glob(p+"/*.csv"):
        t = open(f).read(); check("Mukesh" not in t and "ODA3" not in t, f+" has name/brand")
shutil.rmtree(tmp)
print("verify: OK" if not fails else f"verify: {fails} failure(s)"); sys.exit(1 if fails else 0)
