# Contribution to ITU-T SG17 — final v1.0 (2026-12-13)

**Contribution to:** ITU-T Study Group 17 (Security), meeting Geneva, 18–29 January 2027
**Question:** Q16/17 — Artificial intelligence (AI) security
**Tasks addressed:** Task 5 (audit / test / monitoring framework, including metrics and toolkits) and Task 8 (agentic AI security control plane: dynamic authorization, policy enforcement, trust governance)
**Source:** Xinghua Zhao, independent expert (individual contribution)
**Contact:** ORCID 0009-0001-0512-1237
**Status:** submission candidate. **Not yet submitted.** No ITU body has reviewed this text.

---

## 1. Abstract

A trust decision about an agentic AI system should be checkable by the relying party from the artefact alone. This contribution proposes six testable requirements (R1–R6) for verifier-side evidence, maps them to Q16/17 Tasks 5 and 8, and offers a public conformance kit as candidate input to the shared test environment. The contribution states its own limits: no independent implementation exists yet, and the kit covers evidence primitives, not agent behaviour.

## 2. Purpose and proposed action

**Proposed action:** Q16/17 is invited to

1. consider R1–R6 as candidate requirements for the Task 5 toolkit and the Task 8 control plane;
2. note the public conformance kit and its negative controls as candidate input to a shared test environment;
3. note that unknown or missing evidence is treated as `NOT_EVALUABLE`, never as `PASS`.

We are **not** proposing a new protocol, a new cryptographic primitive, or a certification scheme.


### 2.1 Mapping to Q16/17 tasks and to R1–R6

| Q16/17 task | What it asks for | Requirements here |
|---|---|---|
| Task 5 — audit/test/monitoring framework incl. metrics and toolkits | measurable, reusable test tooling | R2, R4, R6 + the public kit (13 suites, 167 vectors, seed benchmark) |
| Task 8 — agentic security control plane | dynamic authorization, policy enforcement, trust governance | R1, R3, R5 (evidence roles, revocation default, evaluation ≠ access) |

The kit is offered as **informational input** to a shared test environment, not as a normative reference.

## 3. Problem

Task 8 asks for dynamic authorization, policy enforcement and trust governance. In current practice these are frequently asserted rather than verified: an evaluation report states "PASS", but the relying party cannot check the binding between the report, the request that was evaluated, and the keys that signed it.

Task 5 asks for metrics and a toolkit. The missing element is not another metric, but a **minimum verifiable unit** over which any metric can be computed.

## 4. Requirements (each testable by a third party)

| ID | Requirement | Verification |
|---|---|---|
| R1 | Evidence MUST be self-describing: algorithm, key identifier, payload binding, issuer, validity window | parse and verify without out-of-band context |
| R2 | Evidence MUST bind to the **request bytes** under a named canonicalisation (RFC 8785 JCS), not to a summary | mutate one semantic field → digest must change; **stability control**: reordering keys, adding insignificant whitespace, or an equivalent numeric form (1 vs 1.0) MUST NOT change the digest |
| R3 | Revocation status MUST be evaluated; a missing status list yields `NOT_EVALUABLE`, never `PASS` | submit evidence without a status list; must not pass |
| R4 | Transparency evidence MUST include a checkpoint; any witness threshold claim must be verifiable | verify inclusion and consistency; zero witnesses must be reported as self-attestation |
| R5 | Evaluator, issuer and verifier MUST be separate roles; an evaluation artefact MUST NOT grant resource access | attempt to use an evaluation artefact as an authorization token; must be rejected |
| R6 | Any conformance claim MUST cite commit, vector set and result; CI status alone is insufficient | re-run the kit at the cited commit and compare |

R3 and R5 are the two that most often fail in operational systems: treating "unknown" as "allowed", and treating an evaluation badge as a permission.

## 5. Framing: three properties of a governed artefact

The requirements can be read as three properties (the LGD framing used by the author; presented here as an organising device, not as an ITU position):

| Property | Meaning | Where it lands |
|---|---|---|
| **Registered** (有籍) | who/what/which version, with provenance | R1, R6 |
| **Evidenced** (有证) | claims backed by verifiable artefacts | R2, R4 |
| **Gated** (有门禁) | decisions default to deny; authorization is separate | R3, R5 |

This framing is offered for discussion only; it carries no normative weight in this contribution.

## 6. Evidence available today (self-reported, reproducible)

Public kit: [interop-conformance-kit](https://github.com/zhaoxinghua09-cell/interop-conformance-kit) (commit `e3bb86f7c716`). CI status is reported as a pointer only; R6 applies to this document as well.

At 2026-12-13, at the cited commit:

- `python tools/compat_selfcheck.py` → **13 suites: 10 pass, 3 pass-with-skips, 0 failed**;
- **167 third-party vectors: 166 agree, 0 disagree, 1 not covered** (the uncovered vector uses a registry value outside the published status-list range; recorded as uncovered, not as pass);
- **reverse direction**: a third-party implementation (PyPI `scitt-cose`) verifies receipts produced by this kit for EdDSA/Ed25519 and ES256; a tampered artefact is rejected;
- a **seed procedural-compliance benchmark** (10 cases, code-based oracle, fail-closed on empty input) is published as a starting point for a Task 5 toolkit.

These figures describe the author's kit at a stated commit. They are not an ITU assessment and do not constitute an independent implementation.

## 7. Threat model (subset addressed)

| Threat | Control | Residual risk |
|---|---|---|
| Forged evidence | signature verification against a pinned key | key compromise |
| Replay to another request | binding to canonical request bytes (R2) | canonicalisation ambiguity |
| Algorithm confusion (`alg=none`, wrong key type) | allowed-algorithm set and key-type binding | implementation defects |
| Stale revocation | status evaluation with `NOT_EVALUABLE` default (R3) | status list unavailable |
| Self-declared independence | role separation (R5), witness threshold (R4) | collusion; currently zero witnesses |

Out of scope: PII minimisation, identity discovery, organisational certification.

## 8. Relationship to existing work

- **SCITT** (RFC 9942/9943) and **COSE** (RFC 9052): the receipt format and signing envelope reuse these; this contribution does not extend them.
- **RFC 9162** (Certificate Transparency): checkpoints and inclusion proofs follow the same structure.
- **IETF AACP** (`draft-levi-agent-certification-00`): role separation between Evaluator, Certification Issuer and Verifier, and the rule that an evaluation credential does not grant resource access, are consistent with R5.
- **FG-TIDA**: related discussions on trust and identity; this contribution stays at the evidence/primitives layer and does not address protocol design.
- **ITU-T X.1060** (cyber defence centre) and SG17 work on security assurance: R3/R4 are intended to be compatible with assurance evidence practices.


## 8.1 What is new here (delta against existing work)

| Existing | Covers | This contribution adds |
|---|---|---|
| SCITT receipts (RFC 9942/9943) | signed receipt format and transparency | verifier-side **requirements** on top of the format, plus a runnable kit with negative controls |
| COSE sign1 (RFC 9052) | signing envelope | algorithm/key-type binding as a **rejection** rule (R1/R5) |
| Certificate Transparency (RFC 9162) | logs, inclusion and consistency proofs | witness-threshold reporting when there are **zero witnesses** (R4) |
| AACP (evaluator/issuer/verifier) | role separation | R5 stated as a **test**: an evaluation artefact must not work as an access token |
| SOPBench-style benchmarks | procedural compliance | a **seed** benchmark (10 cases, code oracle, fail-closed) at the evidence layer |

No new wire format, no new cryptographic primitive.

## 9. Limitations (stated by the author)

1. **No independent implementation** of this profile exists (E3 = 0 in the author's evidence scale).
2. The 13 suites cover receipt, serialisation and status-list primitives; they do **not** cover agent behaviour.
3. The seed benchmark has 10 cases; a Task 5 toolkit would need 100+ cases and sandboxed execution.
4. The author has no ITU membership claim; this is an individual contribution.
5. We do not claim conformity with any ITU-T Recommendation: Q16/17 consists of study questions, not test-vector specifications.

## 10. References

1. ITU-T SG17 Q16/17, *Artificial intelligence (AI) security* (question text).
2. RFC 9052 — COSE: Structures and Process.
3. RFC 9942 / RFC 9943 — SCITT receipts and architecture.
4. RFC 9162 — Certificate Transparency v2.
5. IETF `draft-ietf-oauth-status-list`.
6. IETF `draft-levi-agent-certification-00` (AACP).
7. Public conformance kit (commit and manifest recorded in Annex A).

## 11. Author declaration

- Author: Xinghua Zhao, independent expert; individual contribution, not an organisational position.
- Conflict of interest: the author maintains the referenced kit and would benefit from its use; disclosed here.
- The kit is published without a licence pending the rights holder's decision; citation does not imply endorsement.

---

## Annex A — Evidence inventory (as of 2026-12-13)

| Asset | State | Where |
|---|---|---|
| Conformance kit | public, CI green | [interop-conformance-kit](https://github.com/zhaoxinghua09-cell/interop-conformance-kit) at commit [`e3bb86f7c716`](https://github.com/zhaoxinghua09-cell/interop-conformance-kit/commit/e3bb86f7c716) |
| External suites | 13 suites (10 pass / 3 pass-with-skips / 0 failed) | [`tools/compat_selfcheck.py`](https://github.com/zhaoxinghua09-cell/interop-conformance-kit/blob/main/tools/compat_selfcheck.py) |
| Third-party vectors | 167 (166 agree / 0 disagree / 1 uncovered) | vectors pinned by commit in reports/interop-result-20261211.json (record dated 2026-12-11; retrieved 2026-12-13) |
| Reverse verification | EdDSA/Ed25519 + ES256 accepted; tampered rejected | `tools/interop_bidirectional.py` |
| Seed benchmark | 10 cases, code oracle, fail-closed | [bench/](https://github.com/zhaoxinghua09-cell/xlgd-trust-scorecard/tree/main/bench) |
| FG-TIDA contributions | 16 items, status Submitted (S2) | TIDA DataTracker, 2026-11-18 … 2026-12-09 |
| ITU coverage measurement | 13 Q16/17 items: **11 mapped** = 3 PASS / 3 PARTIAL / 5 GAP; **2 unmapped (Q3, Q7)** — not counted as pass | reports/itu-first-test-20261212.md (2026-12-12) |

---

© 2026 Xinghua Zhao (ORCID 0009-0001-0512-1237). All rights reserved. This contribution is a public record for ITU standards work and may be quoted or reproduced for that purpose with attribution. No other redistribution licence is granted.