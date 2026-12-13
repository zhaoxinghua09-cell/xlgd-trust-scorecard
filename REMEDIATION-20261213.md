# 整改与第三方验证执行清单 · 首轮取证（2026-12-13 12:1x）

> 输入：`2026-12-13_核心生态全量整改与第三方验证执行清单.xlsx`（R-001…R-015）。
> 本轮只做**只读取证**：拉当前 main SHA、PR 状态、Actions、账本行数；不改代码、不合并、不发布、不联系外部。
> 证据：`reports/remediation-20261213/facts.json`（含取数时间 2026-12-13T12:09+08:00）。

## 零、三条先说的发现

1. **清单快照已经过期一处**：R-003 写"PR #937、#933 开放"，实测 **#937 已于 2026-12-13T03:26Z 关闭**，仅 #933 开放（0 review / 0 comment）。任何按清单原文执行的动作都会落空——**先核 SHA/PR 再动手**。
2. **R-002 的"两本空账本"确认属实**：`records/all.jsonl` 7 行（sha256 `c10beac3…`），`interop/filed.jsonl` 与 `outward/outside-runs.jsonl` 均为 **0 字节**。清单说的"没有收到 vs 尚未登记"仍是未解问题。
3. **R-015 属实**：`stevenzhao07/medxpert-skills` **archived=true**（最后推送 2026-11-22），没有迁移指引就等于死的。

## 一、逐条状态（首轮）

| 编号 | 对象 | 本轮取证 | 判定 | 卡点 |
|---|---|---|---|---|
| R-001 | ORB 外部复跑 | head `e3518758`（12-13T04:06Z）；selftest 最近一次 success（此前一次 failure）；外部账本为空 | **BLOCKED** | 需要 ≥2 名非维护者；打包/邀请需批准 |
| R-002 | ORB 三本账本 | 7 行 / 0 字节 / 0 字节；sha256 已记 | **ACTIVE** | 需区分"未收到"与"未登记"；不得补造 |
| R-003 | UIBC-Core | head `27d48db4`；#937 **closed**、#933 open（27 文件/17 commits）；LGD CI / security-baseline / Vector package 三工作流 success | **ACTIVE** | 协议审阅未做；开放 PR 无 review |
| R-004 | UIBC-Bench | head `cb002149`（12-11）；bench workflow success；历史有 failure | **NEXT** | 干净环境重跑未做 |
| R-005 | LGD-Eval/lgd-gate | eval head `e0fb63da`；gate head `67284984`；CI success | **NEXT** | 跨组件一致性未跑 |
| R-006 | 端到端集成 | 仅组件清单 | **NEXT** | 交换对象与样例未定义 |
| R-007 | 外部验证登记 | E3=0（沿用证据登记册） | **BLOCKED** | 无外部验证者；不得包装关联账号 |
| R-008 | ITU use-cases PR #23 | open，2 comments，14 commits，clean；head `0ad8a30` | **ACTIVE** | review 逐条回应未做；截止 2027-01-10 内部稿 |
| R-009 | W3C agent-identity PR #6 | open，1 文件，0 review；head `cc7bf8d0` | **ACTIVE** | 差异分析一页未写 |
| R-010 | 治理 MCP 产品化 | 未测 | **NEXT** | 干净环境安装/演示未做 |
| R-011 | 商业化 | 0 客户证据 | **NEXT** | 试点说明未写 |
| R-012 | 发现度 | 无搜索控制台数据 | **NEXT** | 关键词清单与周记录未建 |
| R-013 | 仓库台账 | 8 仓已采（sha/license/archived/head date） | **ACTIVE** | 全量核心仓清单未齐 |
| R-014 | 发布与安全 | 未见 SBOM/漏洞扫描台账 | **NEXT** | 逐仓扫描未做 |
| R-015 | MedXpert | `medxpert-skills` archived=true | **ACTIVE** | 归档原因与迁移指引缺失 |

## 二、已归档证据（可复核）

- `facts.json`：8 仓 head/license/archived/pushed、4 PR 状态（含 reviews/comments 数）、3 本账本行数与 sha256、7 仓最近 3 次 Actions；
- 关键 SHA：uibc-core `27d48db4`、uibc-bench `cb0021494`、lgd-eval `e0fb63da`、lgd-gate `67284984`、ORB `e3518758`、use-cases `0ad8a306`、agent-identity `cc7bf8d0`、medxpert-skills `e0f7b798`（archived）。

## 三、下一步（按清单优先级，只做能出证据的）

1. **R-003**：读 #933 的 27 文件 diff，列阻塞；把"#937 已关"写进清单更正；
2. **R-002**：用 ORB 自己的诊断脚本重跑，输出"未收到/未登记"分类表（不补造）；
3. **R-013**：把 8 仓扩到全部核心仓（含 UIBC/LGD-Eval/SynomosAI 三组织）；
4. **R-004/R-014**：干净环境跑 bench + 逐仓 SBOM/漏洞扫描（只读，可当场做）；
5. **R-001/R-007**：只能等外部人，先出"邀请包 + 回执模板"，不代发。

## 四、不主张

- 本件是**首轮只读取证**，不是整改完成；R-001/R-007 仍是 0 外部回执。
- 不把 CI 绿当安全认证；不把 PR 提交当标准采纳。
