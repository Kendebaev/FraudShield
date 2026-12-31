# DIP-6. Requirements and architecture review

31 December 2026 · Design baseline `f126e33` · [Requirements and API](../docs/report.md#6-functional-requirements) · [Planned verification](../tests/verification_plan.md)

This is a consistency review of the design. It records no runtime test results, teammate sign-off or supervisor approval.

## Changes to the three views

| View | Discrepancy | Correction |
| --- | --- | --- |
| [Context](../diagrams/context.pdf) · [source](../diagrams/context.mmd) | An optional reputation provider appeared in the check flow. The role of the evaluation corpus was ambiguous. | Google handles optional sign-in. The analysis route receives the pasted input and language choice. No URL is opened or sent to a reputation provider. The team supplies a versioned model from offline evaluation. |
| [Use cases](../diagrams/usecase.pdf) · [source](../diagrams/usecase.puml) | A single actor obscured access conditions and FR8 had no corresponding use case. | The signed-in owner inherits ordinary checking. UC3–UC5 require a session. UC5 concerns an existing check owned by the caller. |
| [Components](../diagrams/components.pdf) · [source](../diagrams/components.mmd) | The previous view suggested the wrapper was already part of the web client and did not show where access was enforced. | React calls one FastAPI service. The analyser runs in process. The history module checks the session and owner, and removes expired records. Telegram is a later client option. |

## Requirements and verification

All routes below have the `/api/v1` prefix. The history and feedback endpoints derive the owner from the session. A client-supplied user identifier cannot grant access.

| ID | Responsibility | Observable check |
| --- | --- | --- |
| FR1 | UC1, React and POST /checks/analyze | T1 checks 1 and 5,000 code points, whitespace and 5,001. No login. |
| FR2 | UC1, analyser | T2 checks visible URL extraction with network access monitored. No requests to submitted destinations or lookup services. |
| FR3 | UC1, API | T3 checks completed responses and distinguishes 4xx error from 5xx unavailable. Neither error has a risk level. |
| FR4 | UC2, result view | T3 checks explanations and advice. A low_signal result gives no guarantee of safety. |
| FR5 | UC1–2, React | T1 checks initial locale, manual switching and preservation of input. API languages are ru and kk, with auto available for analysis. |
| FR6 | UC3–4, POST /history and GET /history | T4f checks Google sign-in and sign-out. T4 verifies reanalysis, content exclusions, owner scoping and list redaction. T4c checks 422 invalid_input with the consent_required field rule for missing or false consent. |
| FR7 | UC4, GET and DELETE /history/{id} | T4d and T4g check owner deletion, expiry after 30 days and removal of linked feedback. Expired, foreign and deleted records return 404. |
| FR8 | UC5, POST /feedback, if enabled | T4 expects 201 for the owner, 401 without a session, 404 for a foreign or deleted record. Reference labels stay unchanged. |
| FR9 | UC3, saved record | T4 checks created_at, model_version and schema_version against the reanalysis. |
| FR10 | Optional Telegram entry to UC1–5 | T8 checks the launch signature and freshness on the server. Direct web checks remain anonymous. |
| NFR1 | API and analyser | T5 records p95 against 2 s for 1,000 requests at concurrency 10 after warm-up. |
| NFR2 | API and React | T3a checks the 4 s server limit. T3b checks the 5 s client deadline with no response. T5 reports failures alongside latency. |
| NFR3 | API, logs and storage | T4 tracks distinct synthetic markers in text, URLs, reasons and error paths. |
| NFR4 | Access control | T4 checks two users, missing sessions and inaccessible IDs. Inspect the repository for committed secrets before deployment. |
| NFR5 | Build and evaluation | T6 repeats a clean setup and records versions, split manifest and configuration. |
| NFR6 | Offline evaluation | T6 reports precision, recall, F1 and confusion matrices by language with mixed items identified. RQ2 compares B1-TU with B1-T on paired items and uses B1-U as a control. |
| NFR7 | Web interface | T7 records unassisted completion for five users. The earlier mockup exercise is separate from testing the implemented interface. |

## Team decisions on optional history

On 31 December 2026, Askhat Amirkhanov confirmed Nurassyl Kendebaev’s agreement on three design decisions.

1. Use Google sign-in for optional history. Anonymous analysis remains independent of Google. Saving still needs express consent for each check and a separate choice to retain the original content.
2. Retain a saved check for 30 days from creation. Its owner may delete it earlier.
3. Remove all linked feedback, including comments, when a check is deleted or expires.

## Proposed implementation and acceptance checks

- **Identity (T4f).** Use Google OpenID Connect over OAuth 2.0 [28]. Protect the sign-in request against forgery. POST /auth/google exchanges a Google ID token for a FraudShield session. Use the provider library to verify signature, audience, issuer and expiry. Map the verified Google subject to the local owner. Do not use an email address or a Telegram launch identity as the owner key. Request no Gmail permissions. Never log credentials or tokens. DELETE /auth/session ends the current session.
- **Expiry (T4g).** Compute retention_until from the server’s creation timestamp in UTC. At or after that instant, omit the record from lists and totals, return 404 for detail, deletion and feedback requests, and schedule physical deletion. A delayed cleanup task must never restore access.
- **Deletion (T4d, T4g).** Scope deletion to the authenticated owner. Enforce a foreign key from feedback.check_id to the check with ON DELETE CASCADE. The same transaction removes the check, stored content and linked feedback. A user deleting one check must leave other records intact.

## Decisions still needed

- Before enabling free-text comments, decide how to handle personal information users might put in them. Feedback stays separate from research labels and training.
- Set the permitted age of Telegram launch data before enabling the wrapper. If it is deferred, record T8 as not applicable for that release.
