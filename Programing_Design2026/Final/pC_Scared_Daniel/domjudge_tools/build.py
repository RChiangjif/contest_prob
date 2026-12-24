#!/usr/bin/env python3
"""Build the DOMjudge zip for Scared Daniel.

1. regenerate data/secret with gen.py
2. make every .ans with submissions/accepted/sol.cpp
3. check the input format of every .in
4. check every answer with an independent numpy implementation
5. run every submission on all tests: accepted ones must pass, wrong_answer ones must fail
6. zip the domjudge/ folder; of submissions/ only ZIP_SUBMISSIONS go in (--with-submissions: all)

Usage: python3 build.py [--with-submissions]
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from collections import Counter

import numpy as np

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
PKG = os.path.join(ROOT, "domjudge")
ZIP = os.path.join(ROOT, "final_scared_daniel.zip")
TIME_LIMIT = 1.0
# submissions put in the zip (the others are only used for the checks above)
ZIP_SUBMISSIONS = [os.path.join("submissions", "accepted", "sol.cpp")]
NUM = r"(0|[1-9][0-9]*)"


def tests():
    out = []
    for kind in ("sample", "secret"):
        d = os.path.join(PKG, "data", kind)
        out += [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".in")]
    return out


def read_ans(t):
    with open(t[:-3] + ".ans") as fh:
        return fh.read().split()


def validate(path):
    with open(path, "rb") as fh:
        text = fh.read().decode("ascii")
    assert text.endswith("\n"), "missing final newline"
    lines = text[:-1].split("\n")
    m = re.fullmatch(" ".join([NUM] * 5), lines[0])
    assert m, "bad first line"
    n, mm, r, c, t = map(int, m.groups())
    assert 1 <= r <= n <= 100 and 1 <= c <= mm <= 100 and 0 <= t <= r * c, "constraints"
    assert len(lines) == 1 + n + r, "wrong number of lines"

    def rows(ls, width):
        pat = re.compile(" ".join([NUM] * width))
        out = []
        for line in ls:
            mt = pat.fullmatch(line)
            assert mt, "bad matrix row"
            vals = list(map(int, mt.groups()))
            assert all(v <= 10**9 for v in vals), "value too large"
            out.append(vals)
        return np.array(out, dtype=np.int64)

    return n, mm, r, c, t, rows(lines[1:1 + n], mm), rows(lines[1 + n:], c)


def mismatch_counts(a, g):
    """Mismatches of every block, computed by shifting instead of looping over blocks."""
    (n, m), (r, c) = a.shape, g.shape
    cnt = np.zeros((n - r + 1, m - c + 1), dtype=np.int64)
    for x in range(r):
        for y in range(c):
            cnt += a[x:x + n - r + 1, y:y + m - c + 1] != g[x, y]
    return cnt


def compile_all(build):
    progs = {}
    for kind in ("accepted", "wrong_answer"):
        d = os.path.join(PKG, "submissions", kind)
        for f in sorted(os.listdir(d)):
            src = os.path.join(d, f)
            if f.endswith(".cpp"):
                exe = os.path.join(build, f.replace(".", "_"))
                subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, src], check=True)
                progs[f"{kind}/{f}"] = (kind, [exe])
            elif f.endswith(".py"):
                progs[f"{kind}/{f}"] = (kind, [sys.executable, src])
    return progs


def run(cmd, inp):
    with open(inp, "rb") as fh:
        start = time.perf_counter()
        res = subprocess.run(cmd, stdin=fh, capture_output=True, timeout=10)
        return res.stdout.decode().split(), time.perf_counter() - start


def category(t):
    name = os.path.basename(t)[:-3]
    return "sample" if name.isdigit() else re.sub(r"^\d+-|-\d+$", "", name)


def main():
    subprocess.run([sys.executable, os.path.join(TOOLS, "gen.py")], check=True)
    ok = True
    build = tempfile.mkdtemp(prefix="scared_build_")
    try:
        progs = compile_all(build)
        ref = progs["accepted/sol.cpp"][1]
        for t in tests():
            if os.sep + "secret" + os.sep in t:
                out, _ = run(ref, t)
                with open(t[:-3] + ".ans", "w") as fh:
                    fh.write(" ".join(out) + "\n")

        print(f"{'test':40} {'n x m':>8} {'r x c':>8} {'t':>5} {'ans':>5}  exact-t last-pos")
        for t in tests():
            n, m, r, c, tt, a, g = validate(t)
            cnt = mismatch_counts(a, g)
            ans = int((cnt <= tt).sum())
            if [str(ans)] != read_ans(t):
                print("numpy check disagrees on", t)
                ok = False
            exact = int((cnt == tt).sum())
            last = ans - int((cnt[:-1, :-1] <= tt).sum())
            print(f"{os.path.relpath(t, PKG):40} {f'{n}x{m}':>8} {f'{r}x{c}':>8} {tt:>5} {ans:>5}  "
                  f"{exact:>7} {last:>8}")

        print("\ntests per category:", dict(Counter(category(t) for t in tests())))
        print(f"total {len(tests())} tests\n")
        for name, (kind, cmd) in progs.items():
            failed, slowest = [], 0.0
            for t in tests():
                out, elapsed = run(cmd, t)
                slowest = max(slowest, elapsed)
                if out != read_ans(t):
                    failed.append(t)
            good = (not failed and slowest < TIME_LIMIT) if kind == "accepted" else bool(failed)
            ok &= good
            cats = sorted(Counter(category(t) for t in failed).items())
            print(f"{'OK ' if good else 'BAD'} {name:36} slowest {slowest:.3f}s, wrong on {len(failed)}"
                  + (f": {', '.join(f'{k} x{v}' for k, v in cats)}" if failed else ""))
    finally:
        shutil.rmtree(build)

    if not ok:
        sys.exit("checks failed, zip not written")
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for dirpath, _, files in os.walk(PKG):
            for f in sorted(files):
                full = os.path.join(dirpath, f)
                rel = os.path.relpath(full, PKG)
                if (rel.startswith("submissions" + os.sep) and rel not in ZIP_SUBMISSIONS
                        and "--with-submissions" not in sys.argv):
                    continue
                z.write(full, rel)
    print(f"\nwrote {ZIP} ({os.path.getsize(ZIP) // 1024} KiB)")
    if not any(os.path.exists(os.path.join(PKG, p)) for p in (
            "problem.pdf", os.path.join("problem_statement", "problem.pdf"))):
        print("note: no problem.pdf in the package yet")


if __name__ == "__main__":
    main()
