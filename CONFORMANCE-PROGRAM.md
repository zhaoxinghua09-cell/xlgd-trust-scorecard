# 一致性计划 v0.1（T5）

> **不是认证，不是第三方评估。** 这是一份"自证 + 可复核"的公开计划：参与者按 README 自行复跑，把日志与结论贴回来；我们只做登记，不做背书。

| 项 | 规则 |
|---|---|
| 参与资格 | 任何人/组织，含竞品 |
| 复跑方式 | 按 `README.md` 的命令，干净环境，记录 OS/Python/commit |
| 提交物 | 命令、完整 stdout、exit code、环境、结论（agree/disagree/not covered） |
| 登记 | 每条给一个编号 `RUN-<日期>-<序号>`，原样归档，不改写 |
| 结论分级 | `reproduced` / `partially reproduced` / `not reproduced` / `not covered`，四种并列，不合并 |
| 撤回 | 发现错误必须发更正，不得删除旧记录 |
| 禁止 | 把登记写成"认证""背书""采纳"；不得用于市场排名 |

## 为什么这样设计

1. 学 CNCF conformance 的"自证 + 公开结果"，但**不发行证书**；
2. 学 SLSA 的分级披露，但**只报可复现性**，不报安全等级；
3. 学 OpenSSF Scorecard 的自动化，但**不评人**，只评产物。

## 现状

- 外部复跑：**0 份**（这是 T5 要补的）。
- 首个公开包：https://github.com/zhaoxinghua09-cell/interop-conformance-kit
