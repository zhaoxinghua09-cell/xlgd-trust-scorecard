# 整改清单 · 第三轮（R-004 实跑 / R-014 安全基线，2026-12-13 12:3x）

> 本轮首次**按 bench 自己的 BASE_SUBJECT 跑了被测物**，并做了 R-014 的 API 级安全基线。
> 边界：未改代码、未合并、未发布；bench 为 `--quick`（9 组），不是全量 12 组。

## R-004 · UIBC-Bench 实跑（--quick，9 组）

- 被测物：`zhaoxinghua09-cell/uibc-core`（bench 的 `BASE_SUBJECT.md` 指定，非 UIBC 组织仓）
- 环境：Windows / CPython **3.13.15**（`C:\Python313`）；未装 Node
- 命令：`python run.py --quick --subject .\subject-uibc-core`
- 结果：

```
9 组全部 ok；合计 PASS=156 BLOCKED=24 REFERENCE=1 SKIP=1；exit 0
相对基线：回归 0、消失 14（未跑组）、新增 94、变化 23
```

- **语义验证（R-004 的核心要求）**：
  - `s01` 有 18 条 BLOCKED、`s09` 4 条 BLOCKED —— 缺前置即 BLOCKED，**不折算 PASS**；
  - 台子自述"BLOCKED=缺前置，REFERENCE=引用第三方，均不算失败"，且 exit 0；
  - 未装 Node 时 JS 侧场景被记 BLOCKED（首次 preflight 已明确提示）。
- 产物：`runs/20261213_123704/`（JUnit + report.html + ATTEST 清单）。
- **未做**：全量 12 组（`python run.py`）、`--strict` 口径、跨机器复跑。

## R-014 · 安全基线（API 级，5 仓）

| 仓 | secret scanning | push protection | vulnerability alerts | dependabot.yml | SECURITY.md | 最新 release |
|---|---|---|---|---|---|---|
| UIBC/uibc-core | disabled | disabled | enabled | ✅ | ✅ | v0.5.8 |
| UIBC/uibc-bench | disabled | disabled | enabled | ❌ | ✅ | 无（404） |
| LGD-Eval/LGD-Eval | 未返回 | 未返回 | **disabled** | ✅ | ✅ | v0.1.0 |
| LGD-Eval/lgd-gate | 未返回 | 未返回 | **disabled** | ✅ | ✅ | v0.1.0 |
| SynomosAI/open-review-bench | disabled | disabled | enabled | ❌ | ✅ | 无（404） |

**三个硬缺口**：
1. **secret scanning + push protection 全关**（公开仓，Free 套餐可能不支持；需确认是套餐限制还是配置未开，不得写成"已防护"）；
2. **LGD-Eval / lgd-gate 的 vulnerability alerts 关闭**——与另三仓不一致；
3. **bench / ORB 无 dependabot 配置**，且两者都无 release（外部复跑无法锚 release）。

仍未做：SBOM 生成与比对、依赖锁文件核对（bench/ORB 仅 requirements.txt）、发布签名、回滚方案。

## 不主张

- `--quick` 通过 ≠ 全量通过；BLOCKED 24 条仍是缺口。
- 安全基线是 API 读出的**配置状态**，不是漏洞扫描结果。
