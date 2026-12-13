# FG-TIDA WG2 备选贡献稿（v0.1，2026-12-13）

**Group:** ITU-T FG-TIDA, Working Group 2 (IBEA)
**Title:** Verifier-side evidence as WG2 input: six testable requirements and a public conformance kit
**Source:** Xinghua Zhao, independent expert (individual contribution)
**Status:** draft. **Not submitted.** For use only if the SG17/DDP channel is unavailable.

---

## 1. What this contributes

A short set of **testable requirements** for evidence that a relying party can check without trusting the producer, plus a public kit that exercises them. It is offered as **input to WG2**, alongside the author's earlier WG2-016 fixture package (status: Submitted).

It does not propose protocol changes and does not claim any FG-TIDA adoption.

## 2. Requirements (candidate input)

| ID | Requirement | Verification |
|---|---|---|
| R1 | Evidence is self-describing: algorithm, key id, payload binding, issuer, validity | parse and verify offline |
| R2 | Evidence binds to canonical request bytes, not a summary | mutate one field; digest must change |
| R3 | Revocation status is evaluated; missing status list yields `NOT_EVALUABLE`, never `PASS` | submit without status list; must not pass |
| R4 | Transparency evidence includes a checkpoint; witness thresholds are verifiable | verify inclusion and consistency; zero witnesses = self-attestation |
| R5 | Evaluator, issuer and verifier are separate roles; evaluation evidence grants no access | use evaluation artefact as token; must be rejected |
| R6 | Conformance claims cite commit, vector set and result | re-run at the cited commit |

## 3. Relation to WG2 deliverables

- **Evaluation fixtures (WG2-016, submitted):** each fixture pairs a positive case with a missing-evidence control. This contribution adds the **verifier-side requirements** those fixtures should satisfy.
- **Control plane (WG2 work on trust decisions):** R3 and R5 are the two rules most often skipped: treating unknown as allowed, and treating an evaluation badge as a permission.
- **Shared test environment:** the kit is offered as a candidate common input, not as a competing fixture set.

## 4. Evidence available today (self-reported, reproducible)

Public kit: `https://github.com/zhaoxinghua09-cell/interop-conformance-kit`

- 13 suites: **10 pass, 3 pass-with-skips, 0 failed**;
- 167 third-party vectors: **166 agree, 0 disagree, 1 not covered** (recorded as uncovered, not passed);
- reverse direction: a third-party library (`scitt-cose`) verifies our receipts (EdDSA/Ed25519, ES256); tampered artefacts are rejected;
- a 10-case seed procedural benchmark (code oracle, fail-closed on empty input).

## 5. Limitations

- No independent implementation exists yet (E3 = 0 in the author's scale).
- The suites cover evidence primitives, not agent behaviour.
- The author has no organisational endorsement; this is an individual contribution.

## 6. Proposed action

WG2 is invited to note R1–R6 as candidate requirements for evaluation evidence and to consider the kit as one input to a shared test environment. Nothing in this contribution asks WG2 to adopt a protocol or a product.

## 7. Relationship to the SG17 submission

The same material has been prepared for SG17 Q16/17 Tasks 5 and 8. If both channels are available, the SG17 submission is preferred; this WG2 text exists so the work is not lost if the DDP path is unavailable.
