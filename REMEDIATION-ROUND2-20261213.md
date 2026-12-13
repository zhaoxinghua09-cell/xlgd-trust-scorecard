# 整改清单 · 第二轮（R-002/003/013/014，2026-12-13 12:1x）

> 承接 `REMEDIATION-20261213.md`。本轮做了三件清单里明确要求的动作：**跑 ORB 自己的诊断脚本**、**读 PR #933 的 27 文件**、**把台账从 8 仓扩到三组织全量**；另查了规则集覆盖。
> 所有动作只读；未改代码、未合并、未发布。

## R-002 · ORB 账本与诊断（已实跑）

```
python diagnose/diagnose.py --check     → 10 check(s), 1 gap(s); 0 problem(s)   exit 0
python diagnose/diagnose.py --selftest  → diagnosis self-test 19/19             exit 0
```

- 结论：**诊断本身是绿的（19/19 自检通过），1 个 gap 就是外部/互操作账本**；
- 账本现状不变：`records/all.jsonl` 7 行、`interop/filed.jsonl` 0 字节、`outward/outside-runs.jsonl` 0 字节；
- "未收到 vs 未登记"仍未分类：脚本只报 gap 存在，不判断原因。**下一步需要用 `diagnose/improvement_backlog.md` 里的口径人工分类**，不得补造回执。

## R-003 · UIBC-Core PR #933（27 文件，0 review）

- 构成：**22 改 + 5 增**；核心是 *reseal* 这条线：
  - 新增 `uibc_core/reseal.py`（147 行）、`tools/reseal.py`（125）、`tests/test_reseal.py`（97）、`docs/RESEAL.md`（68）、`governance/reseal-run.json`（33）；
  - 改 `governance/transparency-log.json`（+110/−38）、`docs/outsider-rerun-receipt.json`（+121/−40）、`tools/check_prepush_obligations.py`、`tools/transparency_gate.py`。
- 状态：open、`mergeable_state=unknown`、**0 review / 0 comment**、17 commits；
- 规则集：`lgd-standard-gate`、`p0-tag-protection`、`release-tags-immutable` 三条生效。
- 阻塞判断（初判）：**不是代码阻塞，是评审阻塞**——27 文件里同时动了治理账本与收据，没有第二双眼睛；按清单要求"逐个开放 PR 给结论"，这份应列为"需协议审阅者"，不能由作者自评合并。

## R-013 · 仓库台账（8 → 81 仓）

| 组织 | 仓数 | 归档 | 说明 |
|---|---|---|---|
| UIBC | 6 | 0 | core/spec/vectors/bench/site |
| LGD-Eval（用户号） | 29 | **6** | 归档含 `silent-failure-catalog`、`uibc-core`(fork)、3 个 robot-* eval |
| SynomosAI | 46 | **43** | 活仓只剩 3 个；43 个归档多为一次性 checker |

**这改变了"核心仓"的定义**：SynomosAI 表面 46 仓，活仓 3 个；LGD-Eval 6 个已归档。台账必须标 `archived`，否则会把归档仓当活跃产品（正是清单 R-013 要防的）。

## R-014 · 规则集覆盖（部分完成）

| 仓 | rulesets |
|---|---|
| UIBC/uibc-core | `lgd-standard-gate` / `p0-tag-protection` / `release-tags-immutable` |
| LGD-Eval/LGD-Eval | `lgd-standard-gate` / `lgd-tag-protection` |
| LGD-Eval/lgd-gate | 同上 |
| **UIBC/uibc-bench** | **0** |
| **SynomosAI/open-review-bench** | **0** |

两个"零规则集"仓恰好是 R-001/R-004 的主对象——先补 `baseline-protection`（deletion + non_fast_forward）再谈外部复跑，否则复跑对象可能被改写。

## 本轮新增证据文件

- `R-002-orb-tree.json`（898 路径，含 `diagnose/diagnose.py` 与账本清单）
- `R-003-pr933.json`（27 文件逐条增删 + 规则集）
- `R-013-repo-ledger.json`（81 仓元数据，含 archived）
- `R-014-rulesets.json`（5 仓规则集）

## 不主张

- diagnose `--check` 绿 ≠ 外部账本已补齐；gap=1 仍在。
- PR #933 的 reseal 工具链"能跑"未经我复跑，只读了 diff。
- 81 仓台账是机器采集，未人工确认"哪个是核心产品"。
