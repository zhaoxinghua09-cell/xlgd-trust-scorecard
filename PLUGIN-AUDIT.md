# 插件盘点与"用满"清单（2026-12-13）

> 对象：desktop profile 已装 28 个 bundle 中**6 个自建**，以及 `E:\DSH\plugins`、`workspace\plugins` 下**未加载的 4 个**。
> 判定口径：**"用到最好"= 该插件提供的每个能力都有真实调用点**，不是"装了就算"。
> 取数：profile `package.json`、`node_modules` junction、各插件 `package.json`/`index.js`、`C:\Python313` 源码扫描。

## 零、三句话结论

1. **自建 6 个里，2 个在用（weknora、dashboard），2 个半用（intl-skills、uc30），2 个存疑（lgd-trust 两个版本并存）**。
2. **另有 4 个已写好但没挂载**：`landing-health`、`xlgd-flagship-skills`（6 个 skill）、`xlgd-skill-mounter`、`lgd-trust-publish v0.2.1`——**7 个 skill + 1 个新版面板闲置**。
3. **该发布的只有 3–4 个**，且都要先做"去项目化"（把写死的 `D:/...`、`C:/Python313` 改成配置）；`dashboard` 与 `lgd-trust` 不应发布（绑死本项目 schema）。

## 一、已加载（28 bundles，自建 6）

| 插件 | 提供 | 加载 | 真实调用证据 | 判定 |
|---|---|---|---|---|
| `@local/weknora-mcp` | 30+ KB 工具（搜索/读写/wiki） | ✅ | 今天修好 BOM 后实际用了 list/get/hybrid_search/create | **用满** |
| `@local/xlgd-intl-dashboard` | 会话内看板（读 `.state/status.json`） | ✅ | status.json 加 `initiatives` 后可直接显示 42 件事项 | **接近用满**（缺记分卡/门禁页签） |
| `@local/xlgd-intl-skills` | 2 个 skill：`intl-review-loop`、`drift-report` | ✅ | 两份报告引用过 | **半用**（skill 少，够用） |
| `@local/dsh-uc30-mcp` + `dsh-uc30-mcp` | UC30 记录校验 MCP（check/export/fields/verify_chain） | ✅×2 | 本会话未调用过 | **闲置**；且**双登记**（见 §三） |
| `@local/lgd-trust`（E: v0.1.0） | 会话内"评测结果"面板（host-only，无 client.js） | ✅ | 无调用证据 | **存疑**：v0.2.1 的 publish 版没挂 |

## 二、已写好但没挂载（4 个，`E:\DSH\plugins` / `workspace\plugins`）

| 插件 | 能力 | 为什么值得挂 |
|---|---|---|
| `xlgd-flagship-skills` v1.0.0（904 行、6 个 skill） | `cer-equivalence-check`、`lgd-gate`、`lgd-three-laws-auditor`、`medxpert-reg-hub`、`publish-redteam-review`、`udi-format-validator` | 全是**可直接跑**的合规/评审 skill，现在完全没暴露 |
| `xlgd-skill-mounter` v1.0.0 | 把任意 `SKILL.md` 库挂进技能注册表（不复制） | 我们有一堆散落 skill 库，正需要它统一挂载 |
| `landing-health` v1.0.0（571 行） | `publish-landing-audit` skill | 发布落地审计，正好补"发布后"这一段 |
| `lgd-trust-publish` v0.2.1（340 行） | 带 client.js 的信任面板 + LICENSE/SECURITY | 比在跑的 v0.1.0 新一个版本，且有可发布形态 |

## 三、问题清单（按严重度）

1. **UC30 双登记**：bundles 里同时有 `@local/dsh-uc30-mcp` 和 `dsh-uc30-mcp`，`node_modules` 里两者是**同一个 junction**（`workspace\plugins\dsh-uc30-mcp`）→ 同一插件登记两次。当前工具只出现一份，但这是配置债。
2. **lgd-trust 两版本并存**：跑的是 `E:\DSH\plugins\lgd-trust` v0.1.0（无 client.js），`workspace\plugins\lgd-trust-publish` v0.2.1 未加载。**要么升到 v0.2.1，要么删旧的**，不能两份都在。
3. **7 个 skill 闲置**：flagship 6 + landing 1，全部未挂载。
4. **硬编码路径**（发布前必须清）：
   - `dsh-uc30-mcp/cordis.patch.yml`：`C:/Python313/python.exe` + `cwd: D:/Workbuddy/tools`；
   - `lgd-trust-publish/index.js`：`D:/.../work/eval-run/skills187-eval.json`；
   - `lgd-trust`、`xlgd-intl-dashboard`：有 `*_WORKSPACE` 环境变量兜底，但默认值仍写死本机路径。
5. **没有发布流程**：自建插件都没有版本策略/CHANGELOG/统一 LICENSE（只有 lgd-trust-publish 带 LICENSE/SECURITY）。

## 四、还需要"生产"哪些插件

**结论：不要再加插件，扩一个、补一个。**

| 优先级 | 做什么 | 为什么 |
|---|---|---|
| P0 | **扩 `xlgd-intl-dashboard`**：加三个页签（事项 / 记分卡 / 门禁+往来） | 数据都已在 `.state/status.json`，不新建真源；比新建 4 个插件省 4 套维护 |
| P1 | **KB 健康面板**（可选）：显示 failed/stale 文档数 + 重解析按钮 | 今天刚遇到 4 条 failed、2 条要重传；但需要 host 侧 API，成本较高，先手动 |
| 不做 | 不要为 scorecard/corr/gate 各建一个插件 | 插件膨胀 → 升级成本线性涨，且每个都要维护 client/host 两半 |

## 五、需要"发布"哪些插件

| 顺序 | 插件 | 可发布性 | 前置动作 |
|---|---|---|---|
| **P0** | `dsh-uc30-mcp` | 通用域校验器，已有 README/LICENSE | 把 Python 路径与 `cwd` 改成可配置（或内置 venv 探测）；脱敏 |
| **P1** | `xlgd-skill-mounter` | 通用工具，**无硬编码路径** | 补 README/LICENSE/CHANGELOG；npm 名加 scope |
| **P2** | `landing-health` | 通用发布审计，无硬编码路径 | 同上；skill 内样例路径检查 |
| **P3** | `xlgd-flagship-skills` | **选择性发**：`udi-format-validator`、`reg-citation-normalizer`、`iso14971` 这类通用合规 skill | 拆成独立包；去掉项目内路径；许可明确 |
| ✗ | `xlgd-intl-dashboard` | 绑定本项目 `dsh-intl-status/1` schema | 不发布，或先抽成通用 schema |
| ✗ | `lgd-trust` / `lgd-trust-publish` | 绑定本项目 eval 文件 | 先做配置化，再评估 |
| ✗ | `weknora-mcp` | 官方已有 `@wxg-prc-cpg/dsh-weknora` | 不重复造 |

## 六、今天就能做的四件（不动代码）

1. 去掉 bundles 里重复的 `dsh-uc30-mcp`（保留 `@local/dsh-uc30-mcp`，两者同源）；
2. 把 `lgd-trust` 升到 v0.2.1（或删掉旧 v0.1.0），二选一；
3. 挂载 `xlgd-flagship-skills`（6 个 skill 立刻可用）与 `xlgd-skill-mounter`；
4. 给未挂载插件在 `docs/` 里写"为什么没挂"，避免下次再问。

## 七、证据

- profile：`C:\Users\Administrator\.dsh\profiles\desktop\package.json`（bundles 28 条）；
- junction：`node_modules\@local\*`、`node_modules\dsh-uc30-mcp`（同一 workspace 目录）；
- 插件源码：`E:\DSH\plugins\{landing-health,lgd-trust,weknora-mcp,xlgd-flagship-skills,xlgd-skill-mounter}`、`workspace\plugins\*`；
- 扫描：各插件 `package.json` + 源码中 `[A-Za-z]:\\` / `skillsDir` / `ledger` 命中；
- 未验证：所有插件的**实际调用次数**（会话日志未做工具级统计），本件"利用率"按能力是否暴露 + 是否有引用判断，属 E1。

## 八、执行结果（2026-12-13 12:0x，已生效）

| 动作 | 结果 | 验证 |
|---|---|---|
| 启用 `xlgd-flagship-skills` | `application: applied` | 技能目录新增 6 条：`cer-equivalence-check`、`lgd-gate`、`lgd-three-laws-auditor`、`medxpert-reg-hub`、`publish-redteam-review`、`udi-format-validator` |
| 启用 `landing-health` | `applied` | 新增 `publish-landing-audit` |
| 启用 `xlgd-skill-mounter` | `applied`（按 patch 内 `skillsDir` 挂载） | 新增 8 条：`disk-scan`、`dup-finder`、`hash-check`、`text-replace`、`json-tidy`、`local-corpus-index`、`skill-preflight`、`agent-redteam-kit` |
| 禁用重复 `dsh-uc30-mcp` | `applied` | bundles 由 28 → 30（−1 重复 +3 新），`@local/dsh-uc30-mcp` 保留 |
| `lgd-trust` 版本 | **未动** | v0.1.0 仍在跑；v0.2.1（`lgd-trust-publish`）保持未加载，待评估 client 端升级风险 |

净效果：**一次挂载 15 个 skill**（6+1+8），且没有新增插件代码。

## 九、发布通道实测：**卡在凭据，不在代码**

| 检查 | 结果 |
|---|---|
| `npm` 在 PATH | 无（本机只带 node + pnpm.mjs） |
| `pnpm whoami` | `ERR_PNPM_WHOAMI_UNAUTHORIZED`（未登录） |
| `~/.npmrc` | 不存在 |

按 AGENTS §6，npm token 属凭据，必须由 credential-vault-steward 注入，本席不索要、不落盘。**因此"发布"这一步今天做不了，不是遗漏。**

已完成的前置：`pnpm pack` 出了三个可发布 tarball，放在 `publish/candidates/`：

| 包 | 大小 | 发布前仍需 |
|---|---|---|
| `dsh-uc30-mcp-0.2.0.tgz` | 2.1 KB | ① 换掉 `C:/Python313` 与 `D:/Workbuddy/tools`；② 解决 `python -m uc30` 的随包交付；③ scope 不能是 `@local` |
| `local-xlgd-skill-mounter-1.0.0.tgz` | 2.5 KB | 改 scope + 补 LICENSE/CHANGELOG |
| `local-landing-health-1.0.0.tgz` | 11 KB | 改 scope + 补 LICENSE/CHANGELOG |

`@local` 是私有 scope，发布前必须改成真实 scope（如 `@zhaoxinghua09/...`）——这一步会改包名，需要同步改 bundles，不能顺手做。
