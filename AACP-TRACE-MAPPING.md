# AACP / TRACE 术语映射（T4，2026-12-13）

> 目的：把我们的实现词表对齐到两份外部草案，避免自造词；**只做映射，不声称兼容通过**。
> 外部依据：[AACP draft-levi-agent-certification-00](https://datatracker.ietf.org/doc/draft-levi-agent-certification/)（2026-10，Experimental）、[TRACE](https://agentrust-io.com/research/trace/)（PyPI `agentrust-trace`）。

| 我们的概念 | AACP 对应 | TRACE 对应 | 差异与动作 |
|---|---|---|---|
| 评测结果（LGD-Eval `verdict`） | Evaluation Profile 的产物；ACC 由 Certification Issuer 依据评测签发 | 记录中的 `verdict` 字段 | AACP 把"评测→签发→验证"三分；我们的 `trust_passport.authorize` 与其一致：**ACC/护照不授予资源访问** |
| 授权决策（`authorize()`） | 无对应（明确不授资源访问） | 由 relying party 按自己的 policy 判 | 术语对齐：我们应把"授权"表述为 **relying-party policy decision** |
| 证据等级 E0–E4 | 无对应 | 无对应 | 我们的扩展；对 AACP 只映射为 "independence of evaluator" 一列 |
| 收据（`merkle_receipt` tag-18 COSE_Sign1） | 证据附件 | `receipt` / `transparency`（SCITT receipt URI） | TRACE 用 SCITT 作锚；我们同源，可互引 |
| 检查点（`checkpoint.py`） | 无 | `checkpoint`（日志 size‖root） | 一致 |
| 见证人（`witness.py`） | 无 | 无（但 Sigstore/Rekor 同类） | 我们保留独立工具，不 import 主库 |
| 撤销 | ACC 撤销 + Token Status List | `revocation` 字段 | 我们目前有 status-list 读取，**缺发布端** |
| 评测者身份 | Evaluator | `verifier` / `evaluator` | 术语冲突点：TRACE 的 verifier≈我们的 verifier；AACP 的 Verifier≈依赖方 |
| 工具调用证据 | 无 | `tool_transcript.hash` + `call_count` | 我们缺这一字段，T3 要补 |
| 策略 | Verifier policy | relying-party policy | 一致 |

## 结论（可引用）

1. "评测 ≠ 授权" 已是 AACP 的明文命题（ACC 不授予资源访问），**不能再当独有壁垒**；应作为对齐项写进贡献。
2. TRACE 的"签名字段只证完整性与持钥、结论由验方判"与我们的证据分级一致，可直接引用其 framing。
3. 我们要补的两处：**撤销发布端**、**工具调用证据字段**（T3 覆盖）。
