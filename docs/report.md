FraudShield

Development of an Application for Detecting Phishing and Fraudulent Messages

First probationary period submission materials

Software Engineering

Updated: 25 December 2026

Team:

- Nurassyl Auesbekuly Kendebaev
- Askhat Nurlanuly Amirkhanov

Supervisor: Azamat Galymzhanovich Serek, Associate Professor

The project supports manual checking of suspicious text and links, with explanations of risk indicators. This submission presents domain analysis, requirements, architecture, mockups and an evaluation plan.

Status: working draft for team and supervisor review. Verified test results and substantive supervisor feedback require actual evidence. Section 11 lists the outstanding evidence.


<!-- TOC -->

# 1 Project proposal

## Problem and target audience

A user receives a message claiming to come from a bank, delivery company or public service and must decide whether to trust its request, link or demand for urgent action. The proposed system helps assess the message before opening a link. The primary audience is mobile device users in Kazakhstan who read messages in Russian or Kazakh.

## Aim

Develop and evaluate an application prototype that accepts message text, identifies phishing and fraud indicators, examines the structure of embedded links and explains the risk in the selected interface language.

## Objectives

1. Study smishing detection approaches and limitations of available datasets.
2. Validate user needs and agree measurable requirements.
3. Prepare an anonymised corpus and annotation guidelines.
4. Implement the client, API, opt-in history and analysis module.
5. Compare rules, a simple text classifier and an extended approach.
6. Evaluate detection quality, false alarms, latency and explanation clarity.

## Scope

The MVP includes manual text entry, URL extraction without visiting links, explanations and optional check history. The main channel is a mobile web application; a Telegram Mini App is considered as a wrapper. Automatic access to SMS or private chats, call analysis, OCR, payment blocking and guarantees of message safety are outside the MVP.

## Engineering challenges and expected outcome

Challenges include combining text and URL analysis, handling two languages and mixed messages, maintaining component contracts, protecting privacy and evaluating reproducibly without data leakage. Expected outputs are an integrated prototype, repository, documentation and a report with measured results. Superiority over existing products is not claimed before testing.


# 2 Relevance and user needs validation

Official Kazakhstan materials describe phishing, fake websites and messenger fraud as current threats [10]. This establishes the problem, but does not by itself demonstrate demand for this application. Research highlights the importance of local language, context and data [1, 2, 7].

| ID | Statement | Evidence and status |
| --- | --- | --- |
| E1 | Phishing and service impersonation are current problems | Supported by official source [10] and 5/5 user discussions (`P1`–`P5`). |
| E2 | Local data matters for evaluation | Supported by research [1, 2, 7]; applicability to our corpus must be evaluated. |
| H1 | Users will manually paste messages | **Partially validated (5/5):** willing to paste suspicious text if no PII/NDA is stored; mobile text selection in long HTML emails/images causes friction. |
| H2 | An explanation is more useful than colour alone | **Validated (5/5):** all participants rejected colour-only verdicts and requested plain-language reasons + concrete advice (with colour as a supplementary cue). |
| H3 | Telegram is preferable to a separate app | **Validated (5/5):** all participants preferred a Telegram Mini App over opening a separate browser; retain Mini App (`FR10`) alongside the web SPA. |
| H4 | Most users need check history | **Refuted (0/5):** none wanted saved history or were willing to register for it; keep anonymous checking as the zero-login default and history strictly opt-in (`FR6`). |

## User discussion findings (DIP-2)

On 14 December 2026, we conducted 5 anonymised user discussions (`P1`–`P5`, ages 20–50: a university student, an office worker using corporate email, two working banking-app users, and an older adult with limited digital experience; 2 RU-preferred and 3 KZ-preferred/bilingual). Participation was voluntary with explicit consent for anonymised notes and quotations; no passwords, verification codes, financial details, or identifiable private correspondence were collected. Full records are stored in `evidence/discussions/P1.md`–`P5.md` and synthesised in `evidence/user_discussions_summary.md`.

Key validated findings and resulting requirement/UX decisions:
- **Mockup usability (NFR7):** 5/5 participants completed the verification, result, and unavailable-state walkthrough unassisted (meeting the ≥ 4/5 threshold on static mockups), while 5/5 flagged the English default UI as a defect → **Decision:** auto-detect `RU`/`KZ` from browser or Telegram locale on first launch (`FR5`).
- **Conservative wording policy:** 5/5 participants interpreted "No clear risk indicators detected" conservatively and stated they would still verify via official banking/eGov apps.
- **Result affordances (`FR4`):** 5/5 requested supplementary colour badges (never colour-only) and quick official Kazakhstan bank/`1414` contact references.
- **Channel & scope note (`DIP-9`):** While `P2` reported a corporate phishing email (matching the supervisor-recommended email focus), 4/5 recent incidents occurred in WhatsApp/Telegram, and 5/5 requested screenshot/OCR or Telegram forwarding (recorded as Post-MVP / Future Work to preserve MVP scope and offline URL safety).


# 3 Scientific literature review

The review covers eight scientific works [1-8], mainly from 2024-2026; XLM-R [8] is retained as foundational research. Full texts were examined for problem definition, data, evaluation and limitations. Posters and preprints are explicitly labelled. Published experiments were not reproduced at this stage; implications for FraudShield are design decisions rather than measured results.

| Source | Approach and useful findings | Limitation and project implication |
| --- | --- | --- |
| [1] Cejas et al., 2026 | Multilingual embeddings for HAM, SPAM and SMISHING; local execution with latency and memory evaluation. | Private corpus; no per-language metrics or concept-drift evaluation. Evaluate language and temporal slices. |
| [2] Ali et al., 2025 | Crowdsourced local messages; zero/few-shot LLMs, per-class F1 and macro-F1. | Mozambique and Portuguese; a static time slice. Adapt the collection protocol, not the reported performance, to Kazakhstan. |
| [3] Timko, Rahman, 2024 | SmishTank: user-submitted smishing examples, brands, domains and reputation at collection time. | Contents vary by version; a phishing corpus does not supply legitimate examples. Record snapshot, date and label provenance. |
| [4] Nahapetyan et al., 2024 | Study of tactics and infrastructure; published messages and campaign groupings. | Similar campaigns can leak across splits. Group templates and domains during evaluation. |

The corpus must record source, language, date, campaign and label provenance as well as text. Foreign-language studies provide methodological guidance, but do not establish performance on Russian and Kazakh messages.


# 3 Scientific literature review continued

| Source | Approach and useful findings | Limitation and project implication |
| --- | --- | --- |
| [5] Hosseinpour, Das, 2025 | Four feature streams: regional entities, structure, CharCNN and context; comparison with individual streams. | Short poster; some spam is labelled smishing using keywords, risking dependence on label rules. Use independent annotation and ablations. |
| [6] Islam et al., 2024 | 21 extracted URL features and a CNN; explanation of feature contributions. | URL classification omits messages without links. High accuracy on the authors' split does not establish generalisation to new campaigns. |
| [7] Togmanov et al., 2025 | KazMMLU evaluates Kazakh, Russian and regional knowledge, showing model limitations. | Knowledge questions are not phishing detection. Use it to motivate language evaluation, not as fraud training data. |
| [8] Conneau et al., 2020 | XLM-R: multilingual pretraining, transfer and the trade-off between language coverage and model capacity. | General NLP benchmarks do not guarantee fraud detection. Compare quality and resources against TF-IDF on the same split. |

## Synthesis and research question

Does combined text and URL-structure analysis provide practically useful fraud detection on a local RU/KZ corpus at an acceptable false-positive rate and response time? Compare it with rules and a simple text classifier. Finding no improvement is also a valid research result.

The intended practical focus is local examples, two languages and understandable explanations. These features alone do not establish scientific novelty: multilingual and locally adapted approaches already exist [1, 2, 5].

## Additional sources

UCI SMS Spam Collection [9] supports a reproducible baseline, but spam/ham is not equivalent to fraud/legitimate. Product documentation [11-14] supports the system comparison; technology documentation [15-20] supports architecture decisions. Full references appear at the end.


# 4 Comparison of existing systems

Four systems are compared against eight common criteria using official descriptions [11-14], checked on 20 October 2026. "Not verified" means no supporting evidence was found in the reviewed source; it does not establish that a feature is absent. Products have not yet been tested on a local corpus.

| Criterion | Scamio [11] | Norton Genie [12] | VirusTotal [13] | Safe Browsing [14] |
| --- | --- | --- | --- | --- |
| Full message text | Yes | Yes | Not the service's primary input | No; URL-focused service |
| URL | Yes | Yes | Yes | Yes |
| Image / screenshot | Yes | Yes | Not verified for message explanation | Not applicable to text analysis |
| User explanation | Analysis and advice described | Yes; explains indicators | Engine and reputation reports | URL threat status |
| RU/KZ quality on local scams | Not verified | Not verified | Not verified | Does not assess text meaning |
| API for our application | Not verified | Not verified | API available; verify terms | API available; usage restrictions |
| Local processing deployment | Not verified | Not verified | Cloud service | Cloud checking |
| Comparison role | Direct functional alternative | Direct functional alternative | URL-component alternative | URL-component alternative |

## Rationale for building FraudShield

Scamio and Genie already address similar user needs. The diploma focuses on engineering and evaluating an independently developed system with a controlled corpus, RU/KZ scenarios, an explicit storage policy and reproducible baselines. Any accuracy, language or privacy advantage must be demonstrated.

Before integrating external URL services, verify pricing, terms, data transfers and API restrictions. The MVP can analyse URL structure locally without sending message text to third parties. Absence from a reputation database does not establish safety.


# 5 Technology selection

These are the technology decisions for the MVP, recorded on 25 December 2026 (DIP-4). Nothing has been implemented or measured yet, and A. N. Amirkhanov's review of this section is not recorded yet. The reconsideration criteria below state when a decision should be reopened.

| Decision | Alternatives | Choice and rationale |
| --- | --- | --- |
| Server API | Python + FastAPI; Node.js + Express; ASP.NET Core | One FastAPI service for the user API and the analysis [15]. The analyser needs Python for scikit-learn [19] in any case. Express [16] or ASP.NET Core [20] would add a second language, a second deployment and an internal network call to a two-person project. Trade-off: analysis load shares the service with history requests. |
| Component communication | Direct call inside the service; REST/JSON between services; gRPC; task queue | The client uses REST/JSON over HTTPS. The API calls the analyser as a separate Python module, so there is no second contract to maintain. gRPC suits separate services; a queue suits long-running jobs, while a check must finish within 5 s (NFR2). |
| Storage | PostgreSQL; SQLite; MongoDB | PostgreSQL supports user, check, version and feedback relationships; JSONB stores explanations [17]. SQLite is simpler locally; MongoDB suits documents but offers no clear advantage for this relational model. |
| Client channel | Mobile web / React; Telegram Mini App; native app | Responsive React web as the main client; Telegram Mini App as a wrapper around the same interface [18], added after the web version (FR10, Should). No app installation is required. |
| Text analysis | Rules; TF-IDF + logistic regression; multilingual encoder | Rules as B0, TF-IDF as B1 [19], encoder as candidate B2 [1,8]. Choose B2 based on measurements. An external LLM requires a separate consent and cost experiment. |

The earlier draft proposed two services, Express for the user API and FastAPI for analysis. It is replaced by one service because the second stack added work without covering any requirement that FastAPI does not cover.

## Reconsideration criteria

Move the analyser into its own service if load tests (T5) show that it prevents the API from meeting NFR1 or NFR2, or if encoder B2 needs different hardware. The analyser therefore stays a separate module with one entry point: text and language in, result out. Also assess reproducible builds, cost and the ability to keep private text out of external services. Next.js is optional: SEO and server rendering are not primary requirements for the checking form.

## Open decision

The sign-in method for history (FR6) is not chosen. It must be agreed before the history endpoints are implemented. Anonymous checking does not depend on it.


# 6 Functional requirements

Must means required for the MVP; Should indicates the next priority. Requirements remain provisional until user discussions and supervisor approval. Acceptance criteria describe future checks, not completed tests.

| ID | Priority | Requirement | Acceptance criterion |
| --- | --- | --- | --- |
| FR1 | Must | RU/KZ text input, 1-5000 characters | Reject empty and over-limit input; accept valid Unicode strings. |
| FR2 | Must | Extract and parse links | Extract all URLs in the control set without automatically visiting or downloading sites. |
| FR3 | Must | Analysis result | Return risk_level, reasons, model_version and status. A failure returns status=unavailable, without a green result. |
| FR4 | Must | Understandable explanation | Each detected signal has an explanation and advice; absence of signals is not a safety guarantee. |
| FR5 | Must | RU/KZ interface selection | Display input controls, results, errors and guidance in the selected language; do not silently translate the original text. |
| FR6 | Must | History with explicit consent | Do not store text by default. Consented records are available only to their owner. |
| FR7 | Must | Delete a saved check | The owner can delete a record; subsequent reads return 404; prohibit access by other users. |
| FR8 | Should | Result feedback | Keep feedback separate from expert labels; do not automatically add it to training data. |
| FR9 | Must | Analysis version tracking | Saved results include algorithm version, timestamp and response schema version. |
| FR10 | Should | Telegram wrapper | If enabled, verify initData signatures server-side; reject forged or expired data. |


# 6 Non-functional requirements

| ID | Priority | Measure | Conditions and acceptance |
| --- | --- | --- | --- |
| NFR1 | Must | Local analysis p95 ≤ 2 s | 1000 requests after warm-up, 10 concurrent clients, 100-2000 characters; record CPU/RAM and versions. Not measured yet. |
| NFR2 | Must | Timeout ≤ 5 s | After timeout, display unavailability and retry; never substitute a safe result. |
| NFR3 | Must | Data minimisation | Do not store raw text without consent or write it to logs. Inspect logs and database using control strings. |
| NFR4 | Must | User isolation | Reject API reads/deletions of another user's history; keep secrets outside the repository. |
| NFR5 | Must | Reproducibility | Clean installation from lock files and README test commands; record model versions and split manifest. |
| NFR6 | Must | Quality by language | Report precision, recall, F1 and confusion matrices separately for RU and KZ; identify mixed-language messages. |
| NFR7 | Should | Interface clarity | 4 of 5 participants complete a check unassisted; report actual counts and comments without population-wide generalisation. |

## Result wording policy

Internal categories are high, suspicious and low_signal. User-facing labels are "High risk", "Suspicious indicators" and "No clear risk indicators detected". Service failures have a separate state. The original "safe" label is replaced because classification errors are unavoidable. Do not display numerical probabilities until calibration has been validated.


# 7 Architecture and use cases

## System context

Users submit text manually and receive an assessment. The team manages corpus and model versions. External URL reputation checks are optional; the default analysis does not visit links. The architecture requires no access to private chats or SMS.

[System context diagram](../diagrams/context.pdf); editable source: [context.mmd](../diagrams/context.mmd).

## Main flow UC1

The user pastes a message → the interface checks length → the API validates the request → the analyser normalises text and extracts URLs → signals are combined → an explanation is returned → the interface displays the result. Saving requires consent and an authenticated owner. A timeout produces an availability error.


# 7 Use case diagram

[Use case diagram](../diagrams/usecase.pdf); editable source: [usecase.puml](../diagrams/usecase.puml).

| Use case | Precondition | Success / exception |
| --- | --- | --- |
| UC1 Check | Text within length limits | FR1-3. A result or explicit error without a safety assessment. |
| UC2 Explanation | Completed analysis | FR4-5. The user sees indicators and next steps. |
| UC3 Save | Sign-in and explicit consent | FR6, FR9. The record belongs to the current user. |
| UC4 History and deletion | Signed-in user | FR7. Other users' records are inaccessible; deleted records cannot be read. |

Feedback FR8 is an optional action after a result. Telegram authentication FR10 applies only when the wrapper is enabled. Anonymous checks do not depend on Telegram.


# 7 Components and data

[Component diagram](../diagrams/components.pdf); editable source: [components.mmd](../diagrams/components.mmd).

| Entity | Purpose and main fields |
| --- | --- |
| User | id, auth_provider, provider_subject; avoid unnecessary profile data. |
| Check | id, user_id, created_at, language, risk_level, reasons_json, urls_json, model_version, schema_version, retention_until; store text and URLs only with separate consent. |
| Feedback | id, check_id, user_id, verdict, comment; keep user opinions separate from expert labels. |
| DatasetItem | id, sanitized_text, language, label, source, source_date, consent_or_license, campaign_group, split, annotation_version. |

Anonymous checks do not create database history. A retention period must be explicit; the provisional proposal is 30 days for opt-in history with immediate deletion available. Agree this period with the team and supervisor before implementation.


# 8 Contracts and traceability

## API contract

Version 1, recorded on 25 December 2026 (DIP-4). This is a design, not an implemented API. All paths start with /api/v1. Requests and responses use JSON in UTF-8 over HTTPS. Endpoints marked "sign-in" require a session token in the Authorization header; checking a message never does.

| Endpoint | Request | Success response |
| --- | --- | --- |
| POST /checks/analyze | text: 1-5000 characters, required. language: ru, kk or auto; default auto. | 200: request_id, status=completed, risk_level, language, reasons[], urls[], model_version, schema_version, processing_ms. Nothing is stored. |
| POST /history (sign-in) | text and language as above. consent: must be true. store_text: true or false; default false. | 201: saved record with id, created_at, retention_until and the result fields. |
| GET /history (sign-in) | limit: 1-50, default 20. offset: default 0. | 200: items[] and total; only the owner's records, newest first, without message text or URLs. |
| GET /history/{id} (sign-in) | Record id in the path. | 200: one saved record; text and urls[] only if store_text was true. |
| DELETE /history/{id} (sign-in) | Record id in the path. | 204 without a body. Later reads return 404. |
| POST /feedback (sign-in) | check_id: own saved record. verdict: correct, incorrect or unsure. comment: optional, up to 500 characters. | 201: id, created_at. Does not change the reference label. |

## Field rules

- text: the pasted message, including any subject or sender lines the user copied. Length is counted in Unicode code points before normalisation. Text containing only whitespace counts as empty.
- risk_level: high, suspicious or low_signal. The API returns no probability because calibration has not been validated.
- reasons[]: code, description and advice. Description and advice contain both ru and kk text, so changing the interface language does not require another check. For low_signal the list may be empty.
- urls[]: raw, host and flags[]. Flags are missing_scheme, idn, ip_address, userinfo and malformed; host is null for a malformed address. The service never opens a link.
- POST /history analyses the text again on the server and saves that result. An anonymous result is not kept on the server, and a result sent back by the client could have been altered.
- retention_until uses the provisional 30-day period from section 7.

## Error model

Every error has the same body: request_id, status and error. The error object contains code, message and, for invalid input, fields[] with name and rule. Status is "unavailable" for 5xx responses and "error" for the rest. An error never contains risk_level, and neither the response nor the log repeats the submitted text. The client shows its own RU/KZ wording for each code.

| HTTP status and code | When | What the client does |
| --- | --- | --- |
| 401 not_authenticated | A sign-in endpoint is called without a valid session. | Offers sign-in; checking stays available. |
| 404 not_found | The record does not exist, was deleted or belongs to another user. The three cases look identical, so other users' records are not revealed. | Says the record is not available and refreshes the list. |
| 413 payload_too_large | The request body exceeds 64 KB. | Asks the user to shorten the text. |
| 422 invalid_input | Rules: missing, empty, too_long, unsupported_value, consent_required or malformed_json. | Marks the field and keeps the entered text. |
| 429 rate_limited | Too many requests. The Retry-After header gives the wait in seconds; the limit is a configuration value. | Shows the wait and keeps the text. |
| 500 internal_error | Unexpected failure. | Shows the unavailable screen and offers retry. |
| 503 analysis_unavailable | The analyser failed, is not loaded or exceeded the 4 s server limit. | Shows the unavailable screen and offers retry; never a low-risk result. |

The client stops waiting after 5 s and shows the same unavailable screen (NFR2). FastAPI's default validation error can repeat the submitted value, so it must be replaced with the format above (NFR3).

Example: {"request_id": "r-102", "status": "error", "error": {"code": "invalid_input", "message": "Request validation failed", "fields": [{"name": "text", "rule": "too_long"}]}}

New optional fields may be added within version 1. Removing or renaming a field, or changing its meaning, requires /api/v2.

## Requirements, components and verification

| Requirement | Component | Verification |
| --- | --- | --- |
| FR1, FR5 | Web + API | T1: empty input, length boundaries, Unicode, language switching. |
| FR2 | URL analyzer | T2: scheme-less URLs, IDN, IP, userinfo and malformed addresses; no network requests. |
| FR3, FR4, FR9 | Analyzer + UI | T3: response schema, version, reasons and service failure. |
| FR6, FR7, NFR3-4 | Auth + API + PostgreSQL | T4: consent, another user's record, deletion and no text in logs. |
| NFR1-2 | API + Analyzer | T5: load and timeout on documented hardware. |
| NFR6 | Data pipeline + evaluator | T6: fixed split; metrics by RU/KZ and class. |
| NFR7 | Web prototype | T7: tasks with 5 users and an error record. |


# 9 UX and mockups

![Checking, result and unavailable-state mockups](../prototype/mockups.png)

Editable vector source: [mockups.svg](../prototype/mockups.svg). Restored from the original report; these are design mockups, not an implemented interface.

## Key interactions

The first screen explains the purpose, input limit and absence of automatic storage. Disable checking for empty input and while a request is running. Results contain a text category, specific indicators and practical advice; colour is only a supplementary cue.

The low-signal state retains: "This does not guarantee safety. Verify the sender through an official channel." Error screens do not show a green checkmark. History controls appear after sign-in; consent to history storage does not imply consent to research use.

The three static mockups cover UC1-2 and the error state. History, Kazakh localisation and Telegram sign-in require further design. Detailed interaction specifications are in `prototype/wireframes.md`. Static mockup validation with 5 participants (`P1`–`P5`, 14 December 2026) met the `NFR7` unassisted-completion target (5/5) and identified three immediate UX refinements: auto-detecting `RU`/`KZ` instead of defaulting to English, adding supplementary colour-coded risk badges, and displaying official Kazakhstan bank/`1414` contact numbers on the result screen.


# 10 Verification and evaluation protocol

## Data and annotation

Planned pilot: 600 anonymised messages, 300 each for RU and KZ. Target per language: 150 fraudulent and 150 legitimate messages (300 fraudulent and 300 legitimate overall). These are collection targets, not an existing dataset. If data is insufficient, report actual coverage and uncertainty instead of replacing authentic data with generated examples.

Sources: lawfully available public corpora; voluntary anonymised examples; controlled artificial examples for unit tests, labelled as synthetic. Remove identifiers and secret codes. Retain language, date, campaign and URL signals; do not automatically open malicious links.

Use two reference classes: fraud and legitimate; uncertain cases require review. Two annotators independently label the first 100 examples, discuss disagreements and refine guidelines. Keywords and suspicious URLs are evidence for annotation, not automatic proof of the true class. Keep advertising spam separate from fraud.

## Splits and baselines

After deduplication, create approximately 60/20/20 train/validation/test splits grouped by campaigns and domains, with language balance. Copies of the same template or campaign must not cross splits. Record the seed, identifiers and configuration hash. Select thresholds on validation only. If dates permit, additionally evaluate a later time slice.

B0: deterministic text and URL rules.

B1: word/character TF-IDF with logistic regression.

B2: multilingual encoder with URL signals. Evaluate after B0/B1; compare text-only, URL-only and combined variants on the same test set.

The proposed operational protocol is detailed in tests/verification_plan.md (DIP-8): annotation and disagreement handling, campaign-grouped splits, training-only preprocessing, frozen validation thresholds, per-language metrics and uncertainty, and planned checks T1-T7. At the nominal 60/20/20 split, each language has approximately 30 fraudulent and 30 legitimate test messages; results will be pilot evidence with limited precision, not a broad performance guarantee. This protocol awaits team and supervisor review; no execution results are claimed.


# 10 Metrics and acceptance criteria

| Verification | Metric and procedure | Provisional criterion |
| --- | --- | --- |
| Detection | Fraud precision, recall and F1; macro-F1; confusion matrix, sample sizes and 95% CI; separately for RU/KZ. | Target recall ≥ 0.85 and FPR ≤ 0.10 per language. Agree thresholds; no results measured yet. |
| Uncertainty | Share of suspicious responses and coverage; compute FPR/recall across binary decisions and report the threshold. | Do not conceal difficult cases by excluding them; report abstention separately. |
| Latency | p50/p95/p99 and error rate; 1000 requests, 10 clients, local analysis, fixed CPU/RAM and versions. | NFR1: p95 ≤ 2 s; timeout ≤ 5 s. |
| Privacy and API | History isolation, deletion, no raw text in logs; HTML and instruction-injection attempts. | Mandatory T1-T4 checks pass; the analyser does not open links. |
| User flow | 5 volunteers; unassisted completion, task time and warning comprehension. | 4/5 complete a check; disclose all errors and small-sample limitations. |
| Comparison | B0/B1/B2 on the same test split; paired bootstrap for the F1 difference; document configurations. | Report actual improvement or its absence; do not import results from other studies. |

## Reporting results

Report configurations, dataset sizes and composition, threshold selection, metrics and limitations. No local quality measurements have been performed yet. If 600 examples do not provide sufficient statistical power, report wide confidence intervals and a plan to expand the corpus.


# 11 Project management and risks

| Participant | Planned responsibility | Recorded repository contribution |
| --- | --- | --- |
| Nurassyl Auesbekuly Kendebaev | Client, API, PostgreSQL, initial data collection and integration. | Initial repository and documentation commits under Kendebaev, including e332442. See merged PR #1. Substantive supervisor review remains pending. |
| Askhat Nurlanuly Amirkhanov | Text classification, URLs and domains, experiments and metrics. | Evaluation protocol (a9b3184), report alignment (bc27b60), and management records (ad92d01) under askmirkhanov-boop; merged PRs #2 and #3. These are documentation contributions, not completed experiments. |

Repository: https://github.com/Kendebaev/FraudShield

YouTrack: https://frauddetect.youtrack.cloud/issues/DIP

GitHub accounts: Kendebaev and askmirkhanov-boop.

YouTrack accounts: admin (Nurassyl) and askmirkhanov (Askhat).

## Working process

One repository serves both team members. Task IDs appear in branches and commit/PR descriptions. The current CSV records owners, expected work, acceptance criteria and priorities; task deadlines must be verified in YouTrack because they are not included in the supplied snapshot.

PRs #1, #2 and #3 were merged on 24 October 2026, and main contains their changes. No formal GitHub reviews were recorded at the readiness check. A merge is not evidence of substantive peer review; the team still needs to record actual review findings and resulting corrections. Future changes should be reviewed by another team member before merging.

The supervisor and commission need access to all materials. The current repository is publicly readable; verify reviewer access to private YouTrack resources or explicitly agree another accessible evidence route. Confirm access before submitting the form.

## Submission preparation

Before the 24 October 2026 submission deadline of 18:00, review the remaining evidence, reconcile the report, verify commission access and prepare the final attachments. The `pre-defense-1` tag identifies the first pre-defense submission snapshot. Use the PDF attachments from that same tagged version. The tag does not establish supervisor approval; after submission, it must remain fixed.

The supplied 24 October snapshot contains 15 assigned tasks: 7 for Nurassyl/admin and 8 for Askhat/askmirkhanov. There are 8 Backlog, 2 Develop and 5 Review tasks; none are marked Done. The assignments identify responsibility, not completed work. See management/README.md, management/tasks.csv and the two-page board/task PDF.


# 11 Risks and submission readiness

| Risk | Owner | Mitigation and review trigger |
| --- | --- | --- |
| Insufficient real Kazakh data | A. N. Amirkhanov | Start a pilot early; evaluate RU/KZ separately. Limit claims and expand collection when data is insufficient. |
| Template leakage across splits | A. N. Amirkhanov | Deduplicate and group campaigns/domains; manually inspect similar messages. |
| False sense of safety | Both members | Use cautious wording, a separate error state and measurement of missed fraud. |
| Disclosure of private text | N. A. Kendebaev | No storage by default; separate consent; no automatic external text analysis. |
| Analysis load slows the shared API service | N. A. Kendebaev | Keep the analyser a separate module with a 4 s limit; measure with T5 and split the service if NFR1 or NFR2 fails. |
| Inaccessible submission links | N. A. Kendebaev | Verify with reviewer access; confirm permissions before submission. |

## Outstanding evidence

1. Completed on 14 December 2026 (DIP-2): records of 5 user discussions; see `evidence/discussions/P1.md`–`P5.md` and `evidence/user_discussions_summary.md`.
2. Substantive supervisor feedback and linked responses.
3. A documented team review of the submitted materials; no formal GitHub reviews were recorded at the readiness check.
4. Verification of task deadlines and reviewer access to the live tracker.
5. The final reviewed submission tag and confirmation that the Microsoft form has been submitted.

Repository contributions, personal task assignments, the updated screenshot PDF, and 5 anonymised user discussion records (`DIP-2`) are now available. They do not yet establish completed ML experiments, formal peer review, or final supervisor approval.


# References

[1] Cejas O. A., Guo Y., Tang Q. (2026). Large-Scale Multilingual SMS Fraud Detection For Telecom Networks. NLPAICS, scientific publication.

https://aclanthology.org/2026.nlpaics-1.7/

[2] Ali F. D. M. A. et al. (2025). MOZ-Smishing: A Benchmark Dataset for Detecting Mobile Money Frauds. AfricaNLP, scientific publication.

https://aclanthology.org/2025.africanlp-1.23/

[3] Timko D., Rahman M. L. (2024). Smishing Dataset I: Phishing SMS Dataset from Smishtank.com. CODASPY, scientific publication; author version on arXiv.

https://arxiv.org/abs/2402.18430

[4] Nahapetyan A. et al. (2024). On SMS Phishing Tactics and Infrastructure. IEEE S&P, scientific publication; authors' materials.

https://github.com/wspr-ncsu/sms-phishing

[5] Hosseinpour S., Das S. (2025). POSTER: A Multi-Signal Model for Detecting Evasive Smishing. WiSec, scientific poster; author version on arXiv.

https://arxiv.org/abs/2505.18233

[6] Islam M. R. et al. (2024). PhishGuard: A Convolutional Neural Network Based Model for Detecting Phishing URLs with Explainability Analysis. Scientific preprint on arXiv.

https://arxiv.org/abs/2404.17960

[7] Togmanov M. et al. (2025). KazMMLU: Evaluating Language Models on Kazakh, Russian, and Regional Knowledge of Kazakhstan. ACL, scientific publication.

https://aclanthology.org/2025.acl-long.701/

[8] Conneau A. et al. (2020). Unsupervised Cross-lingual Representation Learning at Scale. ACL, foundational scientific publication.

https://aclanthology.org/2020.acl-main.747/

[9] UCI Machine Learning Repository (2012). SMS Spam Collection. Dataset.

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

[10] Government portal of the Republic of Kazakhstan (2026). Law and order and protection of citizens' digital rights [translated title]. Official information on fraud.

https://www.gov.kz/org/aqmola-selinograd/press/news/details/1308837?lang=ru

Access and documentation check date: 20 October 2026. The first eight entries [1-8] are scientific works; the others are data, official materials and documentation. Links continue on the next page.


# References continued

[11] Bitdefender (n.d.). Scamio. Official product description.

https://www.bitdefender.com/en-sg/consumer/scamio

[12] Norton (n.d.). FAQ: Norton Genie. Official product support.

https://support.norton.com/sp/en/us/home/current/solutions/v20230717145233467

[13] VirusTotal (n.d.). How it works; Private Scanning. Official documentation.

https://docs.virustotal.com/docs/how-it-works

[14] Google (n.d.). Safe Browsing. Official documentation.

https://developers.google.com/safe-browsing

[15] FastAPI (n.d.). Features. Official documentation.

https://fastapi.tiangolo.com/features/

[16] Express (n.d.). Express web framework. Official documentation.

https://expressjs.com/

[17] PostgreSQL (n.d.). JSON Types. Official documentation.

https://www.postgresql.org/docs/current/datatype-json.html

[18] Telegram (n.d.). Telegram Mini Apps. Official documentation.

https://core.telegram.org/bots/webapps

[19] scikit-learn (n.d.). Text feature extraction. Official documentation.

https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction

[20] Microsoft (n.d.). ASP.NET Core APIs overview. Official documentation.

https://learn.microsoft.com/en-us/aspnet/core/fundamentals/apis?view=aspnetcore-10.0

Additional VirusTotal privacy documentation: https://docs.virustotal.com/docs/private-scanning. Published product descriptions require practical verification; pricing and usage conditions have not been assumed.
