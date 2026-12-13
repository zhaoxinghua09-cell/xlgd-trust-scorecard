# 竞品与最佳实践更新（2026-12-13）

> 承接 2026-11-08 / 11-09 / 11-20 三轮竞品调研（KB: `竞品对照与断崖领先路线_PROPOSAL`、`直接同类竞品对标_PROPOSAL`、`竞品标准增量核查_20261120`、`competitive-moat-research-20261109`），本轮做三件事：**补 11-20 之后的变化、把"最好"落到可检验的做法、给出可测的超越目标**。
> 口径：外部项目只看公开材料（官网/草案/PyPI/论文），**未安装未实跑**，一律标 EXTERNAL/ NOT VERIFIED；"超越"是目标，不是现状。
> 取数：2026-12-13 上午，web_search + KB hybrid_search；IETF 草案以 Datatracker 元数据为准。

## 一、11-20 之后的新增/变化（EXTERNAL）

| 来源 | 变化 | 对我们的意义 |
|---|---|---|
| [TRACE（agentrust-io）](https://agentrust-io.com/research/trace/) / PyPI `agentrust-trace 0.11.0` | 把"运行时证明"做成**可携带的签名记录**：模型、策略、工具调用、`tool_transcript.hash`、SCITT receipt URI；明确写"签名只证完整性与持钥，不证结论"；v0.3 加硬件来源 | 与我们的收据/证据分层同构；它的"**依赖方可按自己的策略判定**"是我们缺的表述层 |
| [AACP draft-levi-agent-certification-00](https://datatracker.ietf.org/doc/draft-levi-agent-certification/)（2026-10，Experimental，2027-04 过期） | 角色三分：**Evaluator / Certification Issuer / Verifier**；ACC 凭证**不授予资源访问**；撤销可走 Token Status List | 我们的"评测≠授权"已被草案写成标准命题——**不能再当独有壁垒**，要当对齐项 |
| [draft-foroughi-agent-protocol-dimensions-01](https://www.ietf.org/ietf-ftp/internet-drafts/draft-foroughi-agent-protocol-dimensions-01.html) | 把协议提案按"传输/身份/发现"基座做维度化比较（A2A = HTTP+OAuth2.1+Agent Card；AGNTCY = ACP+VC） | 可直接借用它的**维度框架**写我们的对照表，避免自造词 |
| [SOPBench（ACL）](https://aclanthology.org/people/sirui-zeng/) | 可执行基准：7 个客服域、167 工具、70 条 SOP、830 用例；**code-based oracle 在 outcome/step/trajectory 三层判定，不用人评也不用 LLM 判官** | 这是"最好"的样子：**程序化判定 + 沙箱 + 负控**。我们 13 套件是格式级，缺这一层 |
| [mcpwatchman（PyPI）](https://pypi.org/project/mcpwatchman/) | MCP 静态扫描：shell exec / SSRF / 反序列化 / 路径穿越 / 原型污染 / SQLi + osv-scanner 依赖漏洞 | 我们的 MCP 供应链安全仍靠 SkillGate 式规则，覆盖面对不上 |
| [attestix 0.5.0](https://pypi.org/project/attestix/) | 身份（UAIT+DID）+ VC + 合规自动化 + 信任分 0–1.0；覆盖 EU AI Act Art.43/Annex V | 同为"全栈自述、无采用记录"；它的**合规映射比我们细** |
| [AGNTCY](https://lists.w3.org/Archives/Public/public-credentials/2025Oct/att-0035/AGNTCY_Infrastructure_for_the_Internet_of_Agents.pdf) | VC + Identity Badge 作为 A2A/MCP 的身份基座，生态在扩 | 我们没有任何 VC/DID 绑定——这是硬缺口 |

## 二、五条线的最佳实践基线（"最好"到底长什么样）

不是"谁最强"，而是**每一层可被检验的上限做法**：

| 层 | 最佳实践（可检验） | 代表 | 我们现状 |
|---|---|---|---|
| 身份/授权 | 身份用 VC/DID 可解析；**授权范围、时限、撤销与身份分离**；委派可衰减且可机器判定 | AGNTCY + OpenA2A AAP + AACP | 有 `authority_compare` 可执行衰减规则（A.1.2 唯一 PASS）；**无 DID/VC 绑定** |
| 收据/透明 | 签名记录 + 公开日志 + 检查点 + 见证人；**验方自行判策略**；离线可验 | SCITT（RFC 9942/9943）+ TRACE + Sigstore/Rekor | 收据/检查点/见证人工具齐、12+6 selftest；**无公开日志部署、0 见证人** |
| 评测/基准 | 沙箱执行 + 程序化 oracle + 负控 + 版本固定 + 可复跑 | SOPBench（830 例） | 13 套一致性 + 68 ITU 单元；**无 agent 行为级基准** |
| 供应链 | 静态规则 + 依赖漏洞 + 来源哈希 + 运行期拦截 | mcpwatchman / MCPGuard | SkillGate 规则 + 编码债扫描；**覆盖窄** |
| 治理/合规 | 控制项映射（NIST/ISO/EU/FDA）+ 证据分级 + 独立审核 | Credo AI / CSA / attestix | 证据分级 E0–E4 + P1–P23；**无企业侧控制映射** |

## 三、差距表（我们 vs 最佳）

| 维度 | 最好的一方 | 我们 | 差距性质 |
|---|---|---|---|
| 外部实现 | TRACE/attestix 有 PyPI 包与文档 | kit 已公开、CI 绿；**E3 独立实现 = 0** | 采用差距（最致命） |
| 身份互操作 | AGNTCY VC 徽章 | 无 DID/VC | 能力缺口 |
| 行为级基准 | SOPBench 830 例 + 三层 oracle | 格式级套件 | 能力缺口 |
| 透明日志 | Rekor/SCITT 公开日志 | 工具齐、未部署 | 部署缺口 |
| 合规映射 | attestix EU AI Act 条款级 | 只有证据分级 | 能力缺口 |
| 标准对齐 | AACP 已把"评测≠授权"写进草案 | 我们概念重合，但未映射术语 | 表述缺口 |
| 可复现 | SLSA/in-toto 生态 | manifest + 哈希 + 15 套件 | 接近 |
| 负控密度 | SOPBench 每例带期望失败 | 我们 13 套件带负控 | 接近（格式层） |

## 四、可测的"超越"目标（不写"最好的"，写"先做到这些"）

每一条都有验收物，做不到就不算：

| # | 目标（30 天） | 验收 |
|---|---|---|
| T1 | **E3 从 0 到 1**：一个非作者按公开 spec 实现或独立复跑，附 commit+命令+结果 | 公开报告 + 第三方署名 + 可复跑 |
| T2 | **透明日志 + 1 名外部见证人**：`merkle_receipt` 起公开日志，`witness.py` 让外部 cosign 一次检查点 | 日志 URL + 见证人签名 + `checkpoint.py` 验证通过 |
| T3 | **程序合规基准 v0.1**：≥100 例、沙箱、code oracle（不用 LLM 判官）、每例带负控 | 与 SOPBench 同构的 runner + 复跑日志 |
| T4 | **AACP/TRACE 术语映射表**：Evaluator/Issuer/Verifier、receipt、policy 逐项对齐 | 一页映射 + 在 SG17 贡献中引用 |
| T5 | **一致性计划 v0.1**（自证+复核，不叫认证）：≥2 个组织复跑 kit | 两份复跑记录 + 公开页 |
| T6 | **公开 scorecard**（OpenSSF 风格）：15 门禁 + 167 向量 + E 级 + 覆盖率 | 一页自动生成的分数与明细 |

90 天：T1–T6 全绿 + 1 份 ITU SG17 贡献（12-21 截止）+ 1 个付费试点意向（不虚构）。

## 五、不能写的（除非 T1–T6 有外证）

- "全面超越 / 世界最好 / 100% 领先"——目前只有**格式级可复跑**领先，采用与独立实现是 0。
- "已被 ITU/W3C 采纳"——16 件是 S2（Submitted），无 S3 以上证据。
- "第三方认证"——E3=0，只有 E2（自测/复跑）。

## 六、证据与不主张

- 本件外部分支全部来自公开网页/草案/PyPI 元数据，**未安装未跑**；能力描述以对方自述为准，标 EXTERNAL。
- 内部分支沿用 KB 与工作区既有数字（167/166/1、13 套件、68 ITU 单元、16 件提交、E2=2/E3=0），取数时间见各自报告。
- 本件不构成对任何竞品的评测结论，也不构成"超越"声明。
