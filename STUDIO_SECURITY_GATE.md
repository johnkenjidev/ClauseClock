# Mandatory studio security release gate

**Status: REVIEW PENDING / RELEASE BLOCKED until evidence is verified.** This document adopts the [John Kenji Studios Security and Privacy Release Standard v1.0](https://github.com/johnkenjidev/studio-core/blob/main/SECURITY_RELEASE_STANDARD.md) for this repository, including all twelve control categories. It is a release requirement, not proof of a completed audit.

## Repository-specific priorities
Private contracts and receipts; document and OCR access isolation, safe parsing, calendar export, notification privacy and deletion.
These are initial priorities, not an exhaustive threat model or confirmed vulnerabilities. Determine actual applicability from the code and deployed configuration.

## Required for every candidate
- Threat model and data inventory; verify all applicable controls in the central standard with production-like config and synthetic accounts.
- Verify anonymous and cross-account denial for every applicable API, database and storage path; UI hiding is not authorization.
- Scan for secrets, vulnerable dependencies, unsafe permissions and release artifact issues; resolve critical/high user-impacting findings before release.
- Record candidate commit/build, environment/config version, reviewer/date, redacted test results for each of the 12 controls, findings/dispositions and release owner approval. Missing/unknown/failed evidence blocks release. N/A requires rationale and review.
- Independent review for sensitive/high-risk features; no unsupported security or privacy claims.
- For existing live deployments, prioritize credible exposure containment and safe remediation immediately; apply the gate before next release.
- Integrate this requirement into the actual deployment or store-submission workflow after inspecting its architecture. Verify a failing synthetic candidate cannot release. Do not bypass the gate or automatically modify live infrastructure. This policy file alone is not CI enforcement.

## Initial evidence record
Candidate commit/build: NOT REVIEWED
Target environment/config: NOT REVIEWED
Controls 1–12: NOT RUN
Open critical/high findings: UNKNOWN (audit pending)
Independent reviewer: NOT ASSIGNED
Release decision: BLOCKED pending evidence
