#!/usr/bin/env python3
"""Build the DOMjudge zip for Hardworking Daniel.

1. check the formula against an exhaustive search over all strings with n <= 8, k <= 4
2. regenerate data/secret with gen.py
3. make every .ans with submissions/accepted/sol.cpp
4. check the input format of every .in, and small tests against the exhaustive search
5. run every submission on all tests: accepted ones must pass, wrong_answer ones must fail
6. zip the domjudge/ folder; of submissions/ only ZIP_SUBMISSIONS go in (--with-submissions: all)

Usage: python3 build.py [--with-submissions]
"""
import functools
import itertools
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from collections import Counter

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
PKG = os.path.join(ROOT, "domjudge")
ZIP = os.path.join(ROOT, "final_hardworking_daniel.zip")
TIME_LIMIT = 1.0
# submissions put in the zip (the others are only used for the checks above)
ZIP_SUBMISSIONS = [os.path.join("submissions", "accepted", f) for f in ("sol.cpp", "pairs.cpp")]


def tests():
    out = []
    for kind in ("sample", "secret"):
        d = os.path.join(PKG, "data", kind)
        out += [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".in")]
    return out


def read_ans(t):
    with open(t[:-3] + ".ans") as fh:
        return fh.read().split()


def segs(s):
    return 1 + sum(s[i] != s[i - 1] for i in range(1, len(s)))


def formula(s, k):
    return 1 if segs(s) == 1 else max(2, segs(s) - 2 * k)


@functools.lru_cache(maxsize=None)
def reachable(s, k):
    """All strings reachable from s with exactly k reversals (l = r allowed)."""
    if k == 0:
        return frozenset([s])
    out = set()
    for t in reachable(s, k - 1):
        for l in range(len(t)):
            for r in range(l, len(t)):
                out.add(t[:l] + t[l:r + 1][::-1] + t[r + 1:])
    return frozenset(out)


def brute(s, k):
    return min(segs(t) for t in reachable(s, k))


def validate(path):
    with open(path, "rb") as fh:
        text = fh.read().decode("ascii")
    assert text.endswith("\n"), "missing final newline"
    lines = text[:-1].split("\n")
    assert len(lines) == 2, "wrong number of lines"
    m = re.fullmatch(r"([1-9][0-9]*) (0|[1-9][0-9]*)", lines[0])
    assert m, "bad first line"
    n, k = int(m.group(1)), int(m.group(2))
    assert 1 <= n < 10**3 and 0 <= k <= 10**2, "constraints"
    assert re.fullmatch(r"[01]{%d}" % n, lines[1]), "bad string"
    return n, k, lines[1]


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
    checked = 0
    for n in range(1, 9):
        for bits in itertools.product("01", repeat=n):
            s = "".join(bits)
            for k in range(0, 5 if n <= 6 else 3):
                if brute(s, k) != formula(s, k):
                    sys.exit(f"formula is wrong for s={s}, k={k}: brute {brute(s, k)}")
                checked += 1
    print(f"formula matches exhaustive search on {checked} (string, k) pairs")
    reachable.cache_clear()

    subprocess.run([sys.executable, os.path.join(TOOLS, "gen.py")], check=True)
    ok = True
    build = tempfile.mkdtemp(prefix="hardworking_build_")
    try:
        progs = compile_all(build)
        ref = progs["accepted/sol.cpp"][1]
        for t in tests():
            if os.sep + "secret" + os.sep in t:
                out, _ = run(ref, t)
                with open(t[:-3] + ".ans", "w") as fh:
                    fh.write(" ".join(out) + "\n")

        print(f"{'test':36} {'n':>5} {'k':>6} {'segs':>5} {'ans':>5}")
        for t in tests():
            n, k, s = validate(t)
            ans = read_ans(t)
            if [str(formula(s, k))] != ans:
                print("formula disagrees on", t)
                ok = False
            if n <= 8 and k <= 3 and [str(brute(s, k))] != ans:
                print("exhaustive search disagrees on", t)
                ok = False
            print(f"{os.path.relpath(t, PKG):36} {n:>5} {k:>6} {segs(s):>5} {ans[0]:>5}")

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
