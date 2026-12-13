#!/usr/bin/env python3
"""from_run.py — 从一次实跑生成 xlgd-exchange/v1 记录，并（可选）立即校验。

用法：
  python exchange/from_run.py --subject-kind skill --subject-id demo \
      --command "python bench/runner.py" --log run.log --exit 0 \
      --verdict PASS --level E2 --rule bench@0.0 --out record.json [--validate]

说明：
- 记录的 artifact_digest 取 --artifact 指定文件的 sha256（缺省取日志本身之外的占位，必须显式给）；
- test_run.log_sha256 取 --log 的字节 sha256；
- authorization 一律写 Unknown（评测不产生授权），除非显式 --granted-by/--granted-basis/--granted-expiry。
"""
import argparse, datetime, hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VALIDATOR = os.path.join(HERE, "validate_exchange.py")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subject-kind", required=True, choices=["agent", "skill", "mcp", "model"])
    ap.add_argument("--subject-id", required=True)
    ap.add_argument("--version", default=None)
    ap.add_argument("--commit", default=None)
    ap.add_argument("--command", required=True)
    ap.add_argument("--env", default=f"{os.name}/{sys.version.split()[0]}")
    ap.add_argument("--log", required=True)
    ap.add_argument("--artifact", default=None, help="被测工件文件（取 sha256）")
    ap.add_argument("--exit", type=int, required=True)
    ap.add_argument("--verdict", required=True,
                    choices=["PASS", "FAIL", "BLOCKED", "INCONCLUSIVE", "NOT_RUN", "UNKNOWN"])
    ap.add_argument("--level", required=True, choices=["E0", "E1", "E2", "E3", "E4"])
    ap.add_argument("--rule", required=True)
    ap.add_argument("--started", default=None)
    ap.add_argument("--ended", default=None)
    ap.add_argument("--out", required=True)
    ap.add_argument("--granted-by", default=None)
    ap.add_argument("--granted-basis", default=None)
    ap.add_argument("--granted-expiry", default=None)
    ap.add_argument("--validate", action="store_true")
    a = ap.parse_args()

    log_hash = sha256_file(a.log)
    art = a.artifact or a.log
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    auth = {"state": "Unknown", "by": None, "basis": "not requested", "expires_at": None}
    if a.granted_by:
        auth = {"state": "Granted", "by": a.granted_by, "basis": a.granted_basis or "unspecified",
                "expires_at": a.granted_expiry}

    rec = {
        "subject": {"kind": a.subject_kind, "id": a.subject_id, "version": a.version, "commit": a.commit},
        "identity": None,
        "identity_absent": True,
        "artifact_digest": {"alg": "sha256", "value": sha256_file(art)},
        "test_run": {"run_id": "RUN-" + now.replace(":", "").replace("-", ""),
                     "command": a.command, "env": a.env,
                     "started_at": a.started or now, "ended_at": a.ended or now,
                     "exit_code": a.exit, "log_sha256": log_hash},
        "rule_version": a.rule,
        "evidence_level": a.level,
        "verdict": a.verdict,
        "authorization": auth,
        "provenance": {"producer": "from_run", "tools": [a.command.split()[0]],
                       "inputs": [os.path.basename(a.log)], "receipt": None},
    }
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("written", a.out)

    if a.validate:
        r = subprocess.run([sys.executable, VALIDATOR, a.out], capture_output=True, text=True)
        print(r.stdout.strip())
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
