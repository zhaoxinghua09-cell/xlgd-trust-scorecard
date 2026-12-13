# xlgd-exchange/v1

统一交换对象的**校验器 v0.1**（零依赖、可离线）。字段定义见 `../remediation/R-006-EXCHANGE-OBJECT.md`。

## 用法

```bash
python exchange/validate_exchange.py record.json      # 0 通过 / 1 不通过 / 2 用法错误
python exchange/validate_exchange.py --selftest       # 8 条正负控
```

当前自检：**8 case(s): 8 matched, 0 mismatched**。

## 硬规则（校验器强制）

1. `identity` 为 null 时 `identity_absent` 必须为 true；
2. `artifact_digest.value` 与 `test_run.log_sha256` 必须是 64 位小写 hex；
3. `verdict` 为 `UNKNOWN`/`INCONCLUSIVE` 时 `authorization` **不得**为 `Granted`；
4. `verdict=PASS` 要求 `exit_code=0`；`verdict=FAIL` 要求 `exit_code!=0`；
5. `authorization=Granted` 必须同时有 `by`、`basis`、`expires_at`；
6. `ended_at` 不得早于 `started_at`。

## 负控（证明它会红）

`--selftest` 里 7 条负例分别触发：非法 kind、非法 hex、UNKNOWN→Granted、PASS 但 exit≠0、identity 空缺 flag、Granted 缺 basis/expiry、时间倒置。

## 边界

- 只校验**结构**，不验证签名、不校验摘要内容是否匹配真实工件；
- 不是标准，不构成"互操作已通过"；
- 接口本身仍是提案（R-006），实现前需评审。
