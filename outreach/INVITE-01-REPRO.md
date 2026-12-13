# DRAFT — NOT SENT

Subject: 5 minutes, one command: an independent re-run of our conformance kit

Hi {name},

I'm not asking for an endorsement. I'm asking whether two commands reproduce on a machine that isn't mine.

1. `git clone https://github.com/zhaoxinghua09-cell/interop-conformance-kit`
2. `python tools/compat_selfcheck.py` (needs `cbor2` + `cryptography`)

What I claim, narrowly: 13 suites, 10 pass, 3 pass-with-skips, 0 failed at commit {sha}. What I do not claim: certification, adoption, or that this proves anything about production safety.

If it fails, that is the useful result — please send the exit code and the last 20 lines. If you'd rather not, ignore this; no follow-up.

— Xinghua Zhao (individual; not speaking for any organization)

> 发送前必须先过 `corr gate` 与 Steven 逐字批准（P10）。本文件仅为草稿。
