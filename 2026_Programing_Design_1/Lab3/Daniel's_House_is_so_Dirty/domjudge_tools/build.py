#!/usr/bin/env python3
"""Build the DOMjudge zip.

1. regenerate data/secret/*.in with gen.py
2. make every .ans with submissions/accepted/sol.cpp
3. check the input format of every .in
4. run every submission on all tests: accepted ones must pass, wrong_answer ones must fail
5. check small tests against an exhaustive search
6. zip the domjudge/ folder

Usage: python3 build.py
"""
import functools
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
PKG = os.path.join(ROOT, "domjudge")
ZIP = os.path.join(ROOT, "lab3_daniels_messy_home.zip")
TIME_LIMIT = 1.0


def tests():
    out = []
    for kind in ("sample", "secret"):
        d = os.path.join(PKG, "data", kind)
        for f in sorted(os.listdir(d)):
            if f.endswith(".in"):
                out.append(os.path.join(d, f))
    return out


def validate(path):
    with open(path, "rb") as fh:
        text = fh.read().decode("ascii")
    assert text.endswith("\n"), "missing final newline"
    lines = text[:-1].split("\n")
    m = re.fullmatch(r"([1-9][0-9]*) ([1-9][0-9]*)", lines[0])
    assert m, "bad first line"
    r, c = int(m.group(1)), int(m.group(2))
    assert 1 <= r * c < 10**5, "r*c out of range"
    assert len(lines) == r + 1, "wrong number of lines"
    row = re.compile(r"[012]( [012]){%d}" % (c - 1))
    for i, line in enumerate(lines[1:], 2):
        assert row.fullmatch(line), f"bad row on line {i}"
    cells = " ".join(lines[1:]).split()
    return r, c, cells.count("1"), cells.count("2")


@functools.lru_cache(maxsize=None)
def brute(h, ones, twos):
    """Largest k reachable when trees 1..h-1 are done and ones/twos are left."""
    best = h - 1
    for t in range(h // 2 + 1):
        o = h - 2 * t
        if t <= twos and o <= ones:
            best = max(best, brute(h + 1, ones - o, twos - t))
    return best


def compile_all(build):
    progs = {}
    for kind in ("accepted", "wrong_answer"):
        d = os.path.join(PKG, "submissions", kind)
        for f in sorted(os.listdir(d)):
            src = os.path.join(d, f)
            name = f"{kind}/{f}"
            if f.endswith(".cpp"):
                exe = os.path.join(build, f.replace(".", "_"))
                subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, src], check=True)
                progs[name] = (kind, [exe])
            elif f.endswith(".py"):
                progs[name] = (kind, [sys.executable, src])
    return progs


def run(cmd, inp):
    with open(inp, "rb") as fh:
        start = time.perf_counter()
        res = subprocess.run(cmd, stdin=fh, capture_output=True, timeout=10)
        elapsed = time.perf_counter() - start
    return res.stdout.decode().split(), elapsed


def main():
    subprocess.run([sys.executable, os.path.join(TOOLS, "gen.py")], check=True)

    build = tempfile.mkdtemp(prefix="daniel_build_")
    try:
        progs = compile_all(build)
        ref = progs["accepted/sol.cpp"][1]

        # answers for secret tests (samples keep the given .ans)
        for t in tests():
            if os.sep + "secret" + os.sep in t:
                out, _ = run(ref, t)
                with open(t[:-3] + ".ans", "w") as fh:
                    fh.write(" ".join(out) + "\n")

        ok = True
        print(f"{'test':42} {'r x c':>11} {'ans':>4}")
        for t in tests():
            r, c, ones, twos = validate(t)
            with open(t[:-3] + ".ans") as fh:
                ans = fh.read().split()
            if r * c <= 30 and [str(brute(1, ones, twos))] != ans:
                print("brute force disagrees on", t)
                ok = False
            print(f"{os.path.relpath(t, PKG):42} {f'{r}x{c}':>11} {ans[0]:>4}")

        print()
        for name, (kind, cmd) in progs.items():
            failed, slowest = [], 0.0
            for t in tests():
                out, elapsed = run(cmd, t)
                slowest = max(slowest, elapsed)
                with open(t[:-3] + ".ans") as fh:
                    if out != fh.read().split():
                        failed.append(os.path.basename(t))
            good = (not failed and slowest < TIME_LIMIT) if kind == "accepted" else bool(failed)
            ok &= good
            print(f"{'OK ' if good else 'BAD'} {name:38} slowest {slowest:.3f}s, "
                  f"wrong on {len(failed)} tests" + (f" (first: {failed[0]})" if failed else ""))
    finally:
        shutil.rmtree(build)

    if not ok:
        sys.exit("checks failed, zip not written")

    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for dirpath, _, files in os.walk(PKG):
            for f in sorted(files):
                full = os.path.join(dirpath, f)
                z.write(full, os.path.relpath(full, PKG))
    print(f"\nwrote {ZIP} ({os.path.getsize(ZIP) // 1024} KiB)")
    if not any(os.path.exists(os.path.join(PKG, p)) for p in (
            "problem.pdf", os.path.join("problem_statement", "problem.pdf"))):
        print("note: no problem.pdf in the package yet")


if __name__ == "__main__":
    main()
