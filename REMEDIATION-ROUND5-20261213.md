# 整改清单 · 第五轮（D1 定性 / 规则集提案，2026-12-13 13:1x）

> 本轮两件：把 D1 的 59 条失败**按文件定性**（只读），以及给 bench/ORB **出规则集提案但不执行**（清单 R-014 边界：改权限需批准）。

## R-004 · D1 失败定性（59 条 → 3 个文件）

| 测试文件 | 行数 | `subprocess` 调 git | `user.name/email` | sign-off | 判定 |
|---|---|---|---|---|---|
| `tests/test_check_dco.py` | 271 | 6 | **10** | 2 | **强环境依赖**：DCO 判定要构造提交与身份 |
| `tests/test_access.py` | 287 | 3 | 0 | 0 | 中：用 git 构造访问场景 |
| `tests/test_axis_thin_audit.py` | 78 | 3 | 2 | 0 | 中：git 对象/空 blob |

**结论（谨慎）**：59 条失败**全部落在会 spawn git 的测试里**，其中 DCO 那个文件直接依赖 `user.name/email`。这与"Windows 本机 git 配置/签名/换行设置不同"高度一致；但**未在干净 Linux 复跑前，不能定性为环境问题**，只能记为"疑似环境依赖，待跨平台复跑"。

要补齐这一步需要：干净 Linux（或 CI）跑同一 commit 的 `pytest tests/test_check_dco.py tests/test_access.py tests/test_axis_thin_audit.py`，比对失败集。**这台机器给不了这个结论。**

## R-014 · 规则集提案（未执行）

对象：`UIBC/uibc-bench`、`SynomosAI/open-review-bench`（当前 rulesets 均为空）。

建议规则：`baseline-protection`

```json
{
  "name": "baseline-protection",
  "target": "branch",
  "enforcement": "active",
  "conditions": { "ref_name": { "include": ["~DEFAULT_BRANCH"], "exclude": [] } },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" }
  ]
}
```

- 为什么：R-001/R-004 的复跑对象必须不可被静默改写；这两条只防删分支与强推，不影响正常合并；
- 怎么执行：GitHub → Settings → Rules → New ruleset → 导入上述 JSON（或 `gh api --method POST repos/{owner}/{repo}/rulesets --input ruleset.json`）；
- **我不执行**：清单 R-014 明写"改权限需批准"；且本仓是他人组织仓（UIBC / SynomosAI），写操作需对应 owner；
- 风险：误加 `required_status_checks` 会把 PR 卡死，所以提案**只含两条最保守规则**。

## 环境变更记录（可回滚）

- 本机 `C:\Python313` 装了 `pytest-timeout`（为区分"用法错误"与"测试失败"）；回滚：`python -m pip uninstall pytest-timeout`。
- 未改任何仓库、未改 profile、未发外部消息。

## 不主张

- D1 的 59 条**不是已定性的环境问题**，只是"全部落在 git 依赖测试里"这一事实；
- 规则集是提案，未生效；bench/ORB 现在仍是零规则集。
