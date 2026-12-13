# 程序合规基准（T3 v0.0）

10 条 seed case，**code-based oracle**，不用人评、不用 LLM 判官。跑法：

```bash
python bench/runner.py            # 期望：10 case(s): 10 matched, 0 mismatched
python bench/runner.py --cases <空目录>   # 期望：exit 2（空输入不得通过）
```

## 它证明什么

- 规则可执行：缺字段、摘要不符、alg=none、状态位为 1 都会 FAIL；
- 缺证据不洗白：无状态列表 / out-of-range / metadata-only → `NOT_EVALUABLE`；
- **fail-closed**：没有 case 时退出 2，不会"空跑算通过"。

## 它不证明什么

- 不是标准，不是认证，不代表覆盖率；
- 只有 10 例，离 T3 的 100 例还差 90 例；
- 未接入沙箱执行，也未被任何外部方复跑。

## 贡献一条 case

放在 `bench/cases/*.json`：`id` / `rule` / `data` / `expect`（PASS|FAIL|NOT_EVALUABLE）/ `note`。
新增前先跑一次空目录负控。
