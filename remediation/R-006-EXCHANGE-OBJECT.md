# R-006 · 统一交换对象（接口提案 v0.1，2026-12-13）

> 清单要求：定义 subject、identity、artifact digest、test run、rule version、evidence level、verdict、authorization、provenance，并给一个端到端样例。
> 本件是**接口提案**，未实现；按清单边界，实现前需评审批准。

## 1. 对象 `xlgd-exchange/v1`

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `subject` | object | 是 | `{kind: agent|skill|mcp|model, id, version, commit}` |
| `identity` | object | 是 | `{scheme: did|vc|oidc, id, issuer, verified_at}`；无身份则 `null` 并置 `identity_absent: true` |
| `artifact_digest` | object | 是 | `{alg: sha256, value}`；对被测工件整体 |
| `test_run` | object | 是 | `{run_id, command, env, started_at, ended_at, exit_code, log_sha256}` |
| `rule_version` | string | 是 | 规则/套件版本（如 `compat_selfcheck@2026-12-12`） |
| `evidence_level` | enum | 是 | `E0|E1|E2|E3|E4`（沿用 `xlgd-evidence/1`） |
| `verdict` | enum | 是 | `PASS|FAIL|BLOCKED|INCONCLUSIVE|NOT_RUN|UNKNOWN` |
| `authorization` | object | 是 | `{state: Granted|Denied|Unknown, by, basis, expires_at}`；**与 verdict 独立** |
| `provenance` | object | 是 | `{producer, tools[], inputs[], receipt?}`；receipt 为 COSE_Sign1 base64 |

## 2. 硬规则

1. `verdict=UNKNOWN/INCONCLUSIVE` **不得**推出 `authorization=Granted`；
2. `evidence_level` 只能由外部证据升，不得自评升级；
3. `test_run.log_sha256` 必须等于原始日志字节哈希（换行模式也计入）；
4. `identity` 缺失时 `identity_absent=true`，不得用作者名冒充身份。

## 3. 端到端样例（最小）

```json
{
  "subject": {"kind":"skill","id":"udi-format-validator","version":"1.2.0","commit":"—"},
  "identity": {"scheme":"did","id":"did:example:abc","issuer":"self","verified_at":"2026-12-13T05:00:00Z"},
  "artifact_digest": {"alg":"sha256","value":"<64 hex>"},
  "test_run": {"run_id":"RUN-20261213-01","command":"python bench/runner.py","env":"Windows/CPython3.13","started_at":"...","ended_at":"...","exit_code":0,"log_sha256":"<64 hex>"},
  "rule_version": "bench@0.0",
  "evidence_level": "E2",
  "verdict": "PASS",
  "authorization": {"state":"Unknown","by":null,"basis":"未申请"},
  "provenance": {"producer":"dsh","tools":["bench/runner.py"],"inputs":["cases/*.json"],"receipt":null}
}
```

## 4. 未做

- 未实现序列化/校验器；
- 未与 AITB/ORB 联调；
- 样例中 `authorization=Unknown` 是刻意的：评测通过不等于授权。
