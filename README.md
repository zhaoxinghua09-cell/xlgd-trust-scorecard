# XLGD trust scorecard（公开）

自动生成的公开记分卡 + 竞品基线 + 超越执行计划。**本仓只放"能被别人复核"的数字**，不放开未验证的宣称。

## 内容

| 文件 | 是什么 |
|---|---|
| `scorecard.md` / `scorecard.html` | 自动生成的记分卡：13 套一致性、23 门禁、九项要求、E 级、台账、事项 |
| `COMPETITOR-UPDATE.md` | 2026-12 竞品与最佳实践更新（六项新变化 + 五层基线 + 差距表） |
| `AACP-TRACE-MAPPING.md` | T4：与 AACP / TRACE 的术语映射 |
| `SURPASS-PLAN.md` | T1–T6：可测的超越目标与 30 天节奏 |
| `bench/` | T3 v0.0：10 条 seed case + code oracle runner（含空输入负控） |
| `CONFORMANCE-PROGRAM.md` | T5：一致性计划 v0.1（自证+复核，**不叫认证**） |
| `outreach/` | T1 邀请草稿（**NOT SENT**，发送前须过 corr gate + P10） |
| `PLUGIN-AUDIT.md` | 插件盘点：28→30 bundle、15 个 skill 挂载、UC30 去重、发布候选 |

## 数字从哪来

- 一致性：`tools/compat_selfcheck.py`（**必须用带 `cbor2`/`cryptography` 的解释器**；DSH 自带 Python 会假红）；
- 门禁：最近一份 `pre-release-report.json`；
- 九项：`STATUS.md`；
- E 级：`reports/evidence/EXTERNAL-REGISTER.json`；
- 台账/事项：`work/submissions-ledger.json`、`config/initiatives.json`。

## 口径（写在前面）

- PASS 只对所列范围成立；CI 绿 ≠ 生产安全。
- **E3=0**：目前没有非作者实现，不称"第三方验证"。
- FG-TIDA 16 件为 S2（Submitted），无 S3 以上证据，不称"采纳"。
- 本仓不主张"全面领先"。

## 许可

待定（不替权利人决定）。引用请注明来源与生成时间。
