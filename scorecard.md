# XLGD 公开 scorecard（2026-12-13）

> 自动生成：`tools/render_scorecard.py`。每个数字都带来源；**做不到的不写通过**。
> 口径：PASS 只对所列范围成立；CI 绿 ≠ 生产安全；E3=0 时不得称“第三方验证”。

| 维度 | 结果 | 来源 |
|---|---|---|
| 一致性套件（13 suites） | 13 suite(s): 10 pass, 3 pass-with-skips, 0 skipped, 0 failed | tools/compat_selfcheck.py（C:\Python313） |
| T3 seed 基准（10 例） | 10 case(s): 10 matched, 0 mismatched | publish/xlgd-scorecard/bench/runner.py |
| 发布前门禁 | BLOCKED 19/23 | work/rats-fixtures-v764-20261213/pre-release-report.json @ 2026-12-13T00:23:39.551Z |
| 九项基本要求 | 7/9 | STATUS.md |
| 外部证据 | E2=2 / E3=0 / E4=0 | reports/evidence/EXTERNAL-REGISTER.json |
| 参与件台账 | 15 件 | work/submissions-ledger.json → .state/status.json |
| 计划事项 | 42 件（active 6 / blocked 10） | config/initiatives.json → .state/status.json |

## 不主张

- 不主张任何 ITU/W3C 采纳：FG-TIDA 16 件为 S2（Submitted），无 S3 以上证据。
- 不主张第三方认证：E3=0。
- 不主张“全面领先”：仅在格式级一致性上可复跑。
