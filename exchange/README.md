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

## 从实跑生成记录（适配器 v0.1）

```bash
python exchange/from_run.py --subject-kind skill --subject-id seed-bench \
  --command "python bench/runner.py --quiet" --log demo-run.log \
  --artifact bench/runner.py --exit 0 --verdict PASS --level E2 \
  --rule "bench@0.0" --out exchange/example-record.json --validate
# written exchange/example-record.json
# PASS: xlgd-exchange/v1
```

已用真实 bench 输出跑通：`exchange/example-record.json`（日志 `demo-run.log`，工件 `bench/runner.py` 的 sha256）。
注意：`authorization` 默认写 `Unknown`——评测不产生授权；只有显式给 `--granted-by/--granted-basis/--granted-expiry` 才会写 `Granted`，且校验器会强制三者齐全。

## 正式 Schema（不用我们的代码也能校验）

`exchange/schema.json`（JSON Schema draft 2020-12）。已验证：

- `example-record.json` 通过 schema；
- 负控 3 条均被 schema 拒绝：`UNKNOWN→Granted`、`PASS` 但 exit≠0、非 64 位 hex 的 `artifact_digest`。

```python
import json, jsonschema
jsonschema.validate(json.load(open("example-record.json")),
                    json.load(open("schema.json")))
```
