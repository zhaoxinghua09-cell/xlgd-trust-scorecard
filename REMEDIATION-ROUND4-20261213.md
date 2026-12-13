# 整改清单 · 第四轮（R-004 全量 / R-014 依赖，2026-12-13 13:0x）

> 本轮跑了 **bench 全量 12 组**（不是 --quick），并采了 5 仓依赖清单。
> 边界：只读；未改被测仓/测试台代码；未改仓库权限。

## R-004 · 全量实跑（两次，因为第一次暴露了分类问题）

### 第一次（环境缺插件）

- 结果：`PASS=164 FAIL=1 BLOCKED=24 REFERENCE=1 SKIP=6`，exit 1；
- 失败：`D1 外人全量单测`，`tail` 明确写着
  `ERROR: usage: python -m pytest ... unrecognized arguments: --timeout`
  → **环境缺 `pytest-timeout`，pytest 以 exit 4（用法错误）退出，bench 判成 FAIL**。

**这是分类问题，不是被测仓失败**：清单 R-004 要求"失败分类正确"。用法错误应记 BLOCKED/INCONCLUSIVE，而不是 FAIL。已在本机装 `pytest-timeout` 复跑（回滚：`pip uninstall pytest-timeout`）。

### 第二次（装完插件）

- 结果：`PASS=161 FAIL=2 BLOCKED=24 REFERENCE=1 SKIP=6`，exit 1；
- `D1` 真跑起来了：**4853 用例 / 59 失败 / 129 跳过 / 510 秒**；
- 59 条失败高度集中在 **DCO/git 相关**：`test_check_dco.py`（17+）、`test_access.py`、`test_axis_thin_audit.py`；
- 另一个失败：`s11 / J17.1 收据仍描述当前这棵树` → `rc=1 OUTSIDER FAIL (1 problem)`，台子提示"commit, or reseal this tree with --run"。

### 判断（不夸大）

- D1 的 59 条**很可能是环境/夹具依赖**（DCO 需要 git 身份与签名夹具），不是被测仓回归；但**未逐条定性前不能这么说**。
- J17.1 是**证据失效**：收据描述的树与当前树不一致（浅克隆/新提交都可能触发），属于"证据时效"类问题，需要 `reseal --run` 或说明克隆条件。
- 台子本身的行为是 fail-closed 的：缺前置记 BLOCKED、exit code 非 0、不会把 BLOCKED 折算 PASS。

## R-014 · 依赖清单（5 仓）

| 仓 | requirements | package.json | 锁文件 | 关键工作流 |
|---|---|---|---|---|
| UIBC/uibc-core | 无（纯标准库） | — | **无** | `build-provenance` / `release-integrity` / `security-baseline` / `codeql-sast` / `sbom?` |
| UIBC/uibc-bench | 无 | — | **无** | `bench.yml` |
| LGD-Eval/LGD-Eval | 无（package.json 0 依赖） | name=lgd-eval@1.0.1 | **无** | `sbom.yml` / `sign-release.yml` / `codeql.yml` |
| LGD-Eval/lgd-gate | 1 条 | — | **无** | `sbom.yml` / `sign-release.yml` / `codeql.yml` |
| SynomosAI/open-review-bench | 2 条 | — | **无** | `selftest.yml` / `receipt-check.yml` |

**结论**：五个仓**都没有依赖锁文件**；core/eval/gate 已有 SBOM/签名/安全基线工作流，bench/ORB 只有最小 CI。R-014 的"依赖锁定 + SBOM"对 bench/ORB 是真空。

## 新增证据

- `runs/20261213_124651/`（第一次全量：D1 exit 4 用法错误）
- `runs/20261213_125240/`（第二次全量：4853/59/129，510s）
- `R-014-deps.json`（5 仓依赖与工作流清单）

## 不主张

- 两次全量都 **exit 1**，不能说"全量通过"；
- D1 的 59 条未逐条定性，不能归因为"环境问题"就结案；
- J17.1 的收据失效未修，不能写"证据仍有效"。
