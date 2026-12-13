#!/usr/bin/env python3
"""seed conformance runner — T3 v0.0

10 seed cases, code-based oracle, no LLM judge. Exit 0 only if every case matches
its expected verdict AND the empty-input control fails closed.
"""
import argparse, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases")

def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()

def evaluate(case):
    r, d = case.get("rule"), case.get("data") or {}
    if r == "required_fields":
        missing = [f for f in case.get("fields", []) if not d.get(f)]
        return ("FAIL", f"missing {missing}") if missing else ("PASS", "all fields present")
    if r == "digest_match":
        got = hashlib.sha256(canon(d.get("payload"))).hexdigest()
        exp = d.get("claimed_digest")
        return ("PASS", "digest matches") if got == exp else ("FAIL", f"digest mismatch {got[:12]}!={str(exp)[:12]}")
    if r == "allowed_alg":
        alg = d.get("alg")
        return ("PASS", alg) if alg in case.get("allowed", []) else ("FAIL", f"alg {alg} not allowed")
    if r == "status_list":
        idx, bits = d.get("index"), d.get("bits", "")
        if idx is None or bits == "":
            return ("NOT_EVALUABLE", "no status list")
        if idx >= len(bits):
            return ("NOT_EVALUABLE", "index out of range")
        return ("PASS", "VALID") if bits[idx] == "0" else ("FAIL", "INVALID")
    if r == "metadata_only":
        return ("NOT_EVALUABLE", "metadata-only draft")
    return ("NOT_EVALUABLE", f"unknown rule {r}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default=CASES)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    files = sorted(f for f in os.listdir(a.cases) if f.endswith(".json")) if os.path.isdir(a.cases) else []
    if not files:
        print("FAIL: no cases (empty input must not pass)")
        return 2
    bad = 0
    for f in files:
        c = json.load(open(os.path.join(a.cases, f), encoding="utf-8-sig"))
        got, detail = evaluate(c)
        ok = got == c.get("expect")
        bad += 0 if ok else 1
        if not a.quiet:
            print(f'{"ok  " if ok else "FAIL"}  {c["id"]:<28} expect={c.get("expect"):<14} got={got:<14} {detail}')
    print(f"\n{len(files)} case(s): {len(files)-bad} matched, {bad} mismatched")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
