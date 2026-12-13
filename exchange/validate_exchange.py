#!/usr/bin/env python3
"""validate_exchange.py — xlgd-exchange/v1 校验器（零依赖，可离线）

用法：
  python exchange/validate_exchange.py record.json
  python exchange/validate_exchange.py --selftest   # 正负控断言
退出码：0 通过；1 不通过；2 用法错误
"""
import json, re, sys

HEX64 = re.compile(r"^[0-9a-f]{64}$")
KINDS = {"agent", "skill", "mcp", "model"}
LEVELS = {"E0", "E1", "E2", "E3", "E4"}
VERDICTS = {"PASS", "FAIL", "BLOCKED", "INCONCLUSIVE", "NOT_RUN", "UNKNOWN"}
STATES = {"Granted", "Denied", "Unknown"}


def err(errors, msg):
    errors.append(msg)


def validate(r):
    e = []
    if not isinstance(r, dict):
        return ["record 不是对象"]

    sub = r.get("subject")
    if not isinstance(sub, dict):
        err(e, "subject 缺失或非对象")
    else:
        if sub.get("kind") not in KINDS:
            err(e, f"subject.kind 非法: {sub.get('kind')!r}")
        if not isinstance(sub.get("id"), str) or not sub.get("id").strip():
            err(e, "subject.id 必须非空字符串")

    ident = r.get("identity")
    if ident is None:
        if r.get("identity_absent") is not True:
            err(e, "identity 为空时必须 identity_absent=true")
    elif not isinstance(ident, dict):
        err(e, "identity 必须是对象或 null")
    else:
        for k in ("scheme", "id"):
            if not ident.get(k):
                err(e, f"identity.{k} 缺失")

    ad = r.get("artifact_digest")
    if not isinstance(ad, dict):
        err(e, "artifact_digest 缺失")
    else:
        if ad.get("alg") != "sha256":
            err(e, "artifact_digest.alg 必须为 sha256")
        if not HEX64.match(str(ad.get("value", ""))):
            err(e, "artifact_digest.value 必须 64 位小写 hex")

    tr = r.get("test_run")
    if not isinstance(tr, dict):
        err(e, "test_run 缺失")
    else:
        for k in ("run_id", "command", "env", "started_at", "ended_at"):
            if not tr.get(k):
                err(e, f"test_run.{k} 缺失")
        if not isinstance(tr.get("exit_code"), int):
            err(e, "test_run.exit_code 必须是整数")
        if not HEX64.match(str(tr.get("log_sha256", ""))):
            err(e, "test_run.log_sha256 必须 64 位小写 hex")
        if tr.get("started_at") and tr.get("ended_at") and str(tr["ended_at"]) < str(tr["started_at"]):
            err(e, "ended_at 早于 started_at")

    if not isinstance(r.get("rule_version"), str) or not r.get("rule_version").strip():
        err(e, "rule_version 必须非空字符串")

    if r.get("evidence_level") not in LEVELS:
        err(e, f"evidence_level 非法: {r.get('evidence_level')!r}")

    v = r.get("verdict")
    if v not in VERDICTS:
        err(e, f"verdict 非法: {v!r}")

    au = r.get("authorization")
    if not isinstance(au, dict):
        err(e, "authorization 缺失")
    else:
        if au.get("state") not in STATES:
            err(e, f"authorization.state 非法: {au.get('state')!r}")
        if au.get("state") == "Granted":
            if not au.get("by"):
                err(e, "authorization=Granted 必须有 by")
            if not au.get("basis"):
                err(e, "authorization=Granted 必须有 basis")
            if not au.get("expires_at"):
                err(e, "authorization=Granted 必须有 expires_at")

    prov = r.get("provenance")
    if not isinstance(prov, dict):
        err(e, "provenance 缺失")
    else:
        if not prov.get("producer"):
            err(e, "provenance.producer 缺失")
        if not isinstance(prov.get("tools", []), list):
            err(e, "provenance.tools 必须是数组")

    # 核心分离规则：未知/不确定不得直接推导为授权
    if v in {"UNKNOWN", "INCONCLUSIVE"} and isinstance(au, dict) and au.get("state") == "Granted":
        err(e, "verdict 为 UNKNOWN/INCONCLUSIVE 时 authorization 不得为 Granted")

    # 退出码与判定一致性
    if isinstance(tr, dict) and isinstance(tr.get("exit_code"), int):
        if v == "PASS" and tr["exit_code"] != 0:
            err(e, "verdict=PASS 但 exit_code != 0")
        if v == "FAIL" and tr["exit_code"] == 0:
            err(e, "verdict=FAIL 但 exit_code == 0")

    return e


GOOD = {
    "subject": {"kind": "skill", "id": "udi-format-validator", "version": "1.2.0"},
    "identity": None, "identity_absent": True,
    "artifact_digest": {"alg": "sha256", "value": "a" * 64},
    "test_run": {"run_id": "RUN-1", "command": "python bench/runner.py", "env": "win/py3.13",
                 "started_at": "2026-12-13T05:00:00Z", "ended_at": "2026-12-13T05:01:00Z",
                 "exit_code": 0, "log_sha256": "b" * 64},
    "rule_version": "bench@0.0", "evidence_level": "E2", "verdict": "PASS",
    "authorization": {"state": "Unknown", "by": None, "basis": "未申请", "expires_at": None},
    "provenance": {"producer": "dsh", "tools": ["bench/runner.py"], "inputs": [], "receipt": None},
}


def selftest():
    cases = []
    cases.append(("good", GOOD, True))
    for name, mutate in [
        ("bad-kind", lambda r: r["subject"].update(kind="robot")),
        ("bad-hex", lambda r: r["artifact_digest"].update(value="xyz")),
        ("unknown-granted", lambda r: (r.update(verdict="UNKNOWN"), r["authorization"].update(state="Granted", by="x", basis="x", expires_at="2027-01-01"))),
        ("pass-exit1", lambda r: r["test_run"].update(exit_code=1)),
        ("identity-null-no-flag", lambda r: r.pop("identity_absent")),
        ("granted-no-basis", lambda r: r["authorization"].update(state="Granted", by="x", basis="")),
        ("time-reversed", lambda r: r["test_run"].update(ended_at="2026-12-13T04:00:00Z")),
    ]:
        rec = json.loads(json.dumps(GOOD))
        mutate(rec)
        cases.append((name, rec, False))

    bad = 0
    for name, rec, should_pass in cases:
        errs = validate(rec)
        ok = (len(errs) == 0) == should_pass
        bad += 0 if ok else 1
        print(f'{"ok  " if ok else "FAIL"}  {name:<26} expect={"PASS" if should_pass else "REJECT"} got={"PASS" if not errs else "REJECT"}  {errs[:2]}')
    print(f"\n{len(cases)} case(s): {len(cases)-bad} matched, {bad} mismatched")
    return 0 if bad == 0 else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) != 2:
        print("usage: python exchange/validate_exchange.py <record.json> | --selftest")
        return 2
    try:
        rec = json.load(open(sys.argv[1], encoding="utf-8-sig"))
    except Exception as ex:
        print("PARSE-ERROR:", ex)
        return 2
    errs = validate(rec)
    if errs:
        for m in errs:
            print("FAIL:", m)
        return 1
    print("PASS: xlgd-exchange/v1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
