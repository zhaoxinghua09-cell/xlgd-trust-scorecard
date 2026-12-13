# 交给 Muse 的投稿包（2026-12-13）

> 目标：把 SG17 Q16/17 贡献件投出去。**注意：SG17 不用 TIDA DataTracker**，用 ITU **MyWorkspace / DDP**；DataTracker 是 FG-TIDA 的通道。两条都写了，按你能进的通道投。
> 本包内所有数字必须原样使用，**不得改写**。

## 一、文件（先校验哈希）

> 另有**可直接粘贴的字段卡**：`SG17-DDP-SUBMIT-CARD.md`（Title / Source / Abstract / Proposed action 全是填好的）。

| 文件 | 用途 | SHA-256 |
|---|---|---|
| `SG17-contribution-FINAL-v1.0.docx` | **上传用**（41,214 B） | `42e56c040d2efe9c3f9df2f9135cf42c25a90c13d725ec1e3d576956986c2ffe` |
| `SG17-contribution-FINAL-v1.0.md` | 纯文本备份（8,605 B） | `3e30831bf42920f2ee521618e49915d70ea5caae430a6f0bacae16df13e2aa25` |
| `evidence-annex.json` | 证据附件（可作补充文件） | 见文件内 |

校验：`certutil -hashfile <文件> SHA256`。

## 一之二、12-15 新人门诊（官方，建议参加）

- 官方名称：**Online Contribution Clinic for ITU-T SG17 Newcomers**
- 时间：**2026-12-15 12:00–14:00 日内瓦时间** = **北京 19:00–21:00**
- 入口：ITU MyWorkspace → **E-meetings**（官网链接指向 `/myworkspace/#/E-meetings`），需先登录
- 它是什么：给第一次投稿的人讲 DDP 怎么填、常见退回原因；不是评审、不是成员资格、不是提交入口
- 去问三件事：① 个人专家能否直接投；② Source 字段怎么填；③ Proposed action 对 Q16/17 怎么写

## 二、渠道 A（首选）：SG17 / DDP
1. 登录 **ITU MyWorkspace**（TIES 账号，或注册参会账号）；
2. 打开 DDP 新提交页：`https://www.itu.int/myworkspace/ddp/new-submission?meeting=T25-SG17-270118`
   （会议：SG17 Geneva 2027-01-18..29；**贡献截止 2026-12-21**）；
3. 填写：
   - **Question**：Q16/17（Artificial intelligence security）
   - **Type**：Contribution
   - **Source / 提交人**：`Xinghua Zhao (independent expert)` —— 不写任何机构
   - **Title**：`Verifier-side evidence for agentic AI trust decisions: a conformance kit and control-plane primitives`
   - **Abstract**：复制正文 §1（Abstract）整段
   - 上传 `SG17-contribution-FINAL-v1.0.docx`
4. 提交后**记录**：文件编号 / 回执页 / 提交时间（UTC）/ 页面截图。

## 三、渠道 B（备选）：TIDA DataTracker（FG-TIDA）

仅当渠道 A 进不去、且你确认 FG-TIDA 仍在收件时使用（截止 **2027-01-19**）：

1. 登录 `https://tida-datatracker.org/`；
2. 新建 FG-TIDA contribution；
3. 组别填 **WG2（IBEA）**，标题同渠道 A；正文同 docx；Source 同上；
4. 提交后记录贡献号（形如 `FG-TIDA-WG2-0xx`）与时间。

**注意**：FG-TIDA 的 ToR §2 把 Agentic AI protocols 排除在外；本件是**证据/控制面**层，不是协议设计，作为 WG2 输入是合适的，但不要写成"FG-TIDA 采纳协议"。

## 四、提交前八查（缺一不发）

1. 能登录（TIES 或注册账号）；
2. Question/组别选对（Q16/17 或 WG2）；
3. Source 只写个人，不写 UIBC/LGD 等机构；
4. 标题、摘要与 docx 完全一致；
5. 文件哈希与上表一致；
6. 不出现"ITU 已认可/采纳"字样；
7. 截止时间未过（12-21 / 1-19）；
8. 上传成功后有编号或回执页。

## 五、提交后必须回传（缺一不算已投）

- 文件编号 / 贡献号；
- 回执页 URL（或截图，含时间）；
- 提交时间（UTC+8 与 UTC 都写）；
- 实际上传文件的 SHA-256（若 DDP 允许回读）；
- 提交后页面上的标题与摘要原文（用于核对未被改写）。

## 六、失败时

- **不要连点重试**：把错误原文（含时间）发回，我来判断是权限、格式还是截止；
- 若提示"not authorized"，说明账号无该 Question 的提交权——回报原文，不要换号硬投。

## 七、不许做

1. 不改任何数字（13/10/3/0、167/166/1、10/10）；
2. 不写"ITU 采纳/认可/认证"；
3. 不以机构名义署名；
4. 不把 FG-TIDA 已有 16 件（S2）说成"已采纳"；
5. 不在提交页附加未列明的个人信息。
