FraudShield

Development of an Application for Detecting Phishing and Fraudulent Messages

First probationary period | Revised working report

Software Engineering

Updated 31 December 2026

Team:

- Nurassyl Auesbekuly Kendebaev
- Askhat Nurlanuly Amirkhanov

Supervisor: Azamat Galymzhanovich Serek, Associate Professor

FraudShield will help people in Kazakhstan assess suspicious emails in Russian and Kazakh by explaining signs of phishing in copied text and visible links. This submission presents domain analysis, requirements, architecture, mockups and an evaluation plan.

Status: working draft for team and supervisor review. Verified test results and substantive supervisor feedback require actual evidence. Section 11 lists the outstanding evidence.


<!-- TOC -->

# 1 Project proposal

## Problem and target audience

A user receives an email claiming to come from a bank, delivery company or public service and must decide whether to trust its request, link or demand for urgent action. The proposed system helps assess the message before opening a link. The primary audience is mobile device users in Kazakhstan who read messages in Russian or Kazakh.

## Aim

Develop and evaluate an application prototype that accepts pasted email text, identifies phishing indicators, examines the structure of embedded links and explains the risk in the selected interface language.

## Objectives

1. Examine email phishing detection methods, the evidence for Russian and Kazakh, and the limits of existing datasets.
2. Validate user needs and agree measurable requirements.
3. Prepare an anonymised email corpus and annotation guidelines.
4. Implement the client, API, opt-in history and analysis module.
5. Compare rules, a simple text classifier and an extended approach.
6. Evaluate detection quality, false alarms, latency and explanation clarity.

## Scope

Users paste an email into a mobile web application. The checker can analyse the subject and sender only if the user includes them. It extracts visible URLs without opening them, explains risk indicators and offers optional history. A Telegram Mini App may later provide the same interface. The MVP excludes inbox access, attachment scanning, automatic reading of SMS or private chats, call analysis, OCR and payment blocking. It cannot guarantee safety.

## Engineering challenges and expected outcome

Challenges include combining text and URL analysis, handling two languages and mixed messages, maintaining component contracts, protecting privacy and evaluating reproducibly without data leakage. Expected outputs are an integrated prototype, repository, documentation and a report with measured results. Superiority over existing products is not claimed before testing.


# 2 Relevance and user needs validation

Official Kazakhstan materials describe phishing, fake websites and messenger fraud as current threats [1]. This establishes the problem, but does not by itself demonstrate demand for this application. Research highlights the importance of local language, context and data [2]–[4].

| ID | Statement | Evidence and status |
| --- | --- | --- |
| E1 | Phishing and service impersonation are current problems | Supported by official source [1] and 5/5 user discussions (`P1`–`P5`). |
| E2 | Local data matters for evaluation | Supported by research [2]–[4]; applicability to our corpus must be evaluated. |
| H1 | Users will manually paste messages | **Partially validated (5/5):** willing to paste suspicious text if no PII/NDA is stored; mobile text selection in long HTML emails/images causes friction. |
| H2 | An explanation is more useful than colour alone | **Validated (5/5):** all participants rejected colour-only verdicts and requested plain-language reasons + concrete advice (with colour as a supplementary cue). |
| H3 | Telegram is preferable to a separate app | **Validated (5/5):** all participants preferred a Telegram Mini App over opening a separate browser; plan a Mini App wrapper (`FR10`) after the web version. |
| H4 | Most users need check history | **Refuted (0/5):** none wanted saved history or were willing to register for it; keep anonymous checking as the zero-login default and history strictly opt-in (`FR6`). |

## User discussion findings (DIP-2)

On 14 December 2026, we conducted 5 anonymised user discussions (`P1`–`P5`, ages 20–50: a university student, an office worker using corporate email, two working banking-app users, and an older adult with limited digital experience; 2 RU-preferred and 3 KZ-preferred/bilingual). Participation was voluntary with explicit consent for anonymised notes and quotations; no passwords, verification codes, financial details, or identifiable private correspondence were collected. Full records are stored in `evidence/discussions/P1.md`–`P5.md` and synthesised in `evidence/user_discussions_summary.md`.

Key validated findings and resulting requirement/UX decisions:
- **Mockup usability (NFR7):** 5/5 participants completed the verification, result, and unavailable-state walkthrough unassisted (meeting the ≥ 4/5 threshold on static mockups), while 5/5 flagged the English default UI as a defect → **Decision:** auto-detect `RU`/`KZ` from browser or Telegram locale on first launch (`FR5`).
- **Conservative wording policy:** 5/5 participants interpreted "No clear risk indicators detected" conservatively and stated they would still verify via official banking/eGov apps.
- **Result affordances (`FR4`):** 5/5 requested supplementary colour badges (never colour-only) and quick official Kazakhstan bank/`1414` contact references.
- **Channel & scope note (`DIP-9`):** While `P2` reported a corporate phishing email (matching the supervisor-recommended email focus), 4/5 recent incidents occurred in WhatsApp/Telegram, and 5/5 requested screenshot/OCR or Telegram forwarding (recorded as Post-MVP / Future Work to preserve MVP scope and offline URL safety).


# 3 Scientific literature review

## 3.1 Detecting phishing in copied email

The proposed checker receives only the text a person pastes. When a user copies a button labelled “View document”, the destination may disappear. A classifier can still examine the request, but it cannot inspect a missing address. This distinction determines which published results apply to the proposed application.

This narrative review examines 15 full texts. Seven studies cover email [5]–[11], including one that also covers SMS. Eight supporting works [2]–[4], [12]–[16] inform annotation, evaluation and model selection. All performance figures describe the cited experiments. The team has yet to test FraudShield.

| Email study | Data and reported finding | Limit on interpretation |
| --- | --- | --- |
| [5] Radolda et al. (2026) | English, Russian and Kazakh email and SMS. Logistic regression on text alone and a hybrid with URL scores both reached F1 = 1.00. | The authors deliberately separated the vocabulary of the two classes. The experiment leaves the benefit of links on authentic mail unresolved. |
| [6] Boldyrikhin and Yadrets (2025) | The authors used 300 Russian emails for training and validation. BiLSTM detected 91.43% of 140 additional phishing emails. | The additional set shared stylistic patterns with the development set and contained only phishing. It cannot estimate false alarms on legitimate mail. |
| [7] Uddin et al. (2026) | On a corpus of 18,634 emails after cleaning, the authors studied transformer predictions. LITA combines word attributions from LIME and Transformers Interpret. | Highlighting influential words leaves open whether Russian and Kazakh readers understand the warning and know what to do. |
| [8] Craven et al. (2026) | With the original class ratio, mean RoBERTa F1 fell from 98.56% on internal tests to 62.56% on 11,502 English examples from E-PhishLLM. | The external challenge used synthetic mail. The decrease measures sensitivity to a change of corpus under these conditions. |
| [9] Meléndez et al. (2024) | On a combined collection of 119,148 emails, RoBERTa achieved 99.43% accuracy and SVM achieved 98.76%. | The 0.67 percentage point difference describes one split. Five runs used the same partition, leaving generalisation to new sources untested. |
| [10] Lopez Mamani and Ibarra-Cabrera (2026) | Linear SVM achieved mean F1 of 0.9589 on SpaPhish and 0.4358 on SpearPhishMX without adaptation. Both collections use Spanish. | The authors removed URLs. The second collection includes an unspecified proportion of attack variants. Multiple factors changed together. |
| [11] Ho et al. (2019) | Across 92 organisations, the authors studied over 113 million employee emails. The detector found 96 of 110 known test incidents of lateral phishing. | One incident can include many messages. The detector used recipient history and link information unavailable in a typical pasted excerpt. |

## 3.2 What changes across collections

Changing the test collection can change which classifier performs best [8], [10]. In [8], logistic regression with TF-IDF reached 70.90% mean F1 on the external challenge, ahead of RoBERTa. In [10], adding 10% of the target collection for training and validation raised BETO’s mean target F1 from 0.4611 to 0.9121 on a separate test partition. These findings support testing a simple baseline on unseen campaigns before selecting a more complex model.

The prevalence of attacks also matters. Ho et al. [11] report fewer than four false alarms per million emails, yet only 23.3% of test alerts corresponded to known attacks. The first measure counts errors across all mail. The second describes what a person sees among alerts. Users who choose suspicious messages for inspection may encounter a very different mix of legitimate and phishing emails from employees receiving routine mail.

# 3 Supporting evidence and limitations

## 3.3 How related research informs the pilot

The following studies address other channels or tasks. Each contributes a method or a reason to run a specific check. Their performance figures cannot establish the accuracy of FraudShield on email.

| Supporting study | Evidence and limitation | Application to FraudShield |
| --- | --- | --- |
| [2] Amaral Cejas et al. (2026) | Multilingual SMS classification included runtime and memory measurements. The private telecom corpus lacks results for each language. | Report Russian and Kazakh metrics separately and measure latency on a documented configuration. |
| [3] Ali et al. (2025) | Contributors in Mozambique supplied Portuguese mobile money messages with local language patterns. The corpus covers a specific service and region. | Sample legitimate and fraudulent mail in the same local contexts. Document language, source and labelling decisions. |
| [4] Togmanov et al. (2025) | KazMMLU covers Russian and Kazakh educational questions in Kazakhstan. It measures knowledge across subjects. | Evaluate both languages directly on phishing and legitimate email. Keep knowledge questions out of the email corpus. |
| [12] Timko and Rahman (2024) | SmishTank records user reports and domain information at submission time. A collection of reported threats cannot establish a normal traffic mix. | Record collection dates and label provenance. Include legitimate mail from comparable sources. |
| [13] Nahapetyan et al. (2024) | The authors grouped 67,991 phishing SMS messages into 35,128 campaigns by content similarity. Counting individual messages can hide repetition. | Keep related templates in one partition. Check for repeated content across splits before training. |
| [14] Hosseinpour and Das (2025) | This poster combines four feature groups. Keywords helped assign some smishing labels, creating a risk that models learn the labelling rule. | Have annotators assess the request and its context independently of the detector. Compare feature groups separately. |
| [15] Islam et al. (2024) | This preprint examines a CNN with 21 features extracted from URLs. Its unit of classification is a URL. | Analyse only addresses present in the input. Report performance on emails with no visible address. |
| [16] Conneau et al. (2020) | XLM-R learns representations across 100 languages. Its benchmarks cover general language tasks. | Test a multilingual encoder against TF-IDF with the same examples and compare inference costs. |

## 3.4 Independence and provenance

Studies [7]–[9] draw on the Subhajournal email collection, either directly or as one part of a larger corpus. The extent of record overlap is unknown. Their results therefore cannot count as three independent replications. Craven et al. [8] also found 419 exact training matches among 6,155 test rows when reconstructing an earlier split. This count describes that reconstruction alone.

The UCI collection [17] separates SMS spam from ordinary messages. Those labels cannot establish phishing intent. The pilot will keep routine advertising separate from the two evaluation classes.

A second source of information loss occurs after copying. Uddin et al. [7] describe a 512-token limit for their RoBERTa input. An email may fit the character limit in Section 8 and still exceed an encoder’s token limit. For each language, the pilot should count truncated inputs and check whether the model missed requests near the end of long emails.

# 3 Research gap and evaluation questions

## 3.5 What remains uncertain

The reviewed studies leave open how much URL structure contributes when a person pastes an authentic Russian or Kazakh email into a checker. Radolda et al. [5] covered both languages, but their templates allowed text alone to separate the classes. The Russian study [6] measured detection on an additional set containing only attacks. The enterprise detector [11] used information unavailable to a manual checker.

The proposed contribution is a paired comparison on previously unseen campaigns under the same input restrictions as the application. An improvement, a decrease or an inconclusive difference would each inform whether the extra URL analysis is useful.

## Main research question

How do structural features of visible URLs affect phishing recall and false alarms when a classifier analyses only the copied text of Russian and Kazakh emails from previously unseen campaigns?

| Question | Planned comparison | Evidence to report |
| --- | --- | --- |
| RQ1. How does detection vary by language? | Evaluate every model separately on Russian and Kazakh emails. | Counts, recall, false-positive rate (FPR), precision and F1 with uncertainty for each language. |
| RQ2. What do visible URLs add? | Compare three B1 variants on the same emails using masked text, URL features, and both together. | Paired change in F1, recall and FPR. Measure URL retention where the original is available. |
| RQ3. How well does detection transfer? | Hold out campaigns. If enough data exist, reserve an additional source or later period for a separate test. | Results by campaign and source with sample sizes. Identify any comparison that coverage prevents. |
| RQ4. What is the cost of higher recall? | Compare B0 and B1 at thresholds selected on validation data. Include B2 if available. | Missed attacks, false alarms and end-to-end response time under the same load. |

In a separate usability check, ask participants to explain one warning and choose a safe next step. Completing the mockup flow alone cannot establish that participants understood a model explanation.

## Reading the published numbers

[5] Section 4.1 describes 720 generated messages and 600 after balancing. Table 2 labels the experiment N = 720 and omits an XLM-R score. The paper leaves the exact test size unclear. Section 4.2 names eight of the eleven URL features it mentions.

[9] Section 4.1 reports 67,912 phishing emails. Table 2 lists 68,912. The authors’ [published dataset](https://huggingface.co/datasets/renemel/compiled-phishing-dataset) supports the first count. Both accounts give the same overall total.

[11] Table 1 reports 316 false positives on the test set. Section 5.2 gives 312. The comparison above uses the consistent count of 96 detected incidents out of 110 known incidents. Unknown missed attacks could change the estimated detection rate.


# 4 Comparison of existing systems

Scamio and Norton Genie assess content submitted by a user. VirusTotal and Google Safe Browsing are compared here only for the URL part of a check. We reviewed vendor documentation [18]–[21] on 31 December 2026. No samples were submitted. "Unverified" means the cited pages do not establish a capability or a performance result. "Outside scope" refers to the particular URL interface reviewed.

| Criterion | Scamio [18] | Norton Genie [19] | VirusTotal [20] | Safe Browsing [21] |
| --- | --- | --- | --- | --- |
| 1. Email text | Accepts a message or email | Accepts pasted email text | Outside scope | Outside scope |
| 2. Links | Accepts a link in chat | Checks a website | Scans a submitted URL | Looks for known threats associated with a URL |
| 3. Screenshot of a message | Accepts images | Accepts screenshots | Outside scope | Outside scope |
| 4. Explanation | Assessment and prevention tips | Reasons and next steps, including uncertain cases | Scanner labels and reports | Threat matches by type |
| 5. Measured RU/KZ email quality | Unverified | Unverified | Outside scope | Outside scope |
| 6. Integration API | Unverified | Unverified | Public API with quotas and use restrictions | Non-commercial API |
| 7. Processing location | Local deployment unverified | Local deployment unverified | Hosted scan. Local deployment unverified | v5 supports local lists and remote lookups |
| 8. Data handling | Chat submissions. Automated processing data kept up to 2 months | Original submissions kept 30 days. Processed text kept 1 year | Standard reports shared with community. Private Scanning is separate | Search sends URLs or hash prefixes, depending on method |

Bitdefender counts the two months from submission. Support requests and third-party chats can have different terms [18]. Norton distinguishes original emails and images from text it processes to remove personal data. Separate rules apply to threat indicators [19].

## What this means for FraudShield

Consider two emails that link to the same legitimate website. One requests a reply with a verification code and the other announces new opening hours. A lookup of the identical URL cannot distinguish those requests. A message may also contain no URL at all. The planned comparison in section 10 tests the contribution of URL structure against a text-only baseline.

Norton lists five languages in which Genie performs best [19]. Neither Russian nor Kazakh appears on that list. This leaves accuracy on local email unknown. The project makes no claim of better detection, language coverage or privacy.

The MVP parses links on the FraudShield server without opening them or sending them to a reputation provider. This avoids sharing a personalised URL with another service but gives up live reputation information. A lack of indicators cannot establish safety.


# 5 Technology selection

The team selected the MVP stack on 25 December 2026 (DIP-4) and agreed how optional history will work on 31 December (DIP-6). Implementation and measurement are pending.

| Decision | Alternatives | Choice and rationale |
| --- | --- | --- |
| Server API | Python + FastAPI; Node.js + Express; ASP.NET Core | One FastAPI service for the user API and the analysis [22]. The analyser needs Python for scikit-learn [23] in any case. Express [24] or ASP.NET Core [25] would add a second language, a second deployment and an internal network call to a two-person project. Trade-off: analysis load shares the service with history requests. |
| Component communication | Direct call inside the service; REST/JSON between services; gRPC; task queue | The client uses REST/JSON over HTTPS. The API calls the analyser as a separate Python module, so there is no second contract to maintain. gRPC suits separate services; a queue suits long-running jobs, while a check must finish within 5 s (NFR2). |
| Storage | PostgreSQL; SQLite; MongoDB | PostgreSQL supports user, check, version and feedback relationships; JSONB stores explanations [26]. SQLite is simpler locally; MongoDB suits documents but offers no clear advantage for this relational model. |
| Client channel | Mobile web / React; Telegram Mini App; native app | Responsive React web as the main client; Telegram Mini App as a wrapper around the same interface [27], added after the web version (FR10, Should). No app installation is required. |
| Text analysis | Rules; TF-IDF + logistic regression; multilingual encoder | Rules as B0, TF-IDF as B1 [23], encoder as candidate B2 [2], [16]. Choose B2 based on measurements. An external LLM requires a separate consent and cost experiment. |

The earlier draft proposed two services, Express for the user API and FastAPI for analysis. It is replaced by one service because the second stack added work without covering any requirement that FastAPI does not cover.

## Reconsideration criteria

Move the analyser into its own service if load tests (T5) show that it prevents the API from meeting NFR1 or NFR2, or if encoder B2 needs different hardware. The analyser therefore stays a separate module with one entry point: text and language in, result out. Also assess reproducible builds, cost and the ability to keep private text out of external services. Next.js is optional: SEO and server rendering are not primary requirements for the checking form.

## Sign-in for optional history

The team selected Google sign-in using OpenID Connect over OAuth 2.0 [28]. The application requests identity only. It never requests mailbox access or sends email content to Google. A user can still check an email if sign-in fails. Signing in alone saves nothing.


# 6 Functional requirements

Must means required for the MVP; Should indicates the next priority. The requirements incorporate the five recorded discussions and remain provisional pending supervisor review. Acceptance criteria describe future checks, not completed tests.

| ID | Priority | Requirement | Acceptance criterion |
| --- | --- | --- | --- |
| FR1 | Must | RU/KZ text input, 1-5000 characters | Count Unicode code points before normalisation. Reject empty, whitespace-only and over-limit input. No sign-in required. |
| FR2 | Must | Extract and parse links | Extract all URLs in the control set without automatically visiting or downloading sites. |
| FR3 | Must | Analysis result | Success returns status=completed, risk_level, reasons and model_version. Use status=error for 4xx and status=unavailable for 5xx. Omit risk_level on errors. |
| FR4 | Must | Understandable explanation | Each detected signal has an explanation and advice; absence of signals is not a safety guarantee. |
| FR5 | Must | RU/KZ interface selection | Use a supported browser or wrapper locale on first launch. Allow switching all controls, results and errors between ru and kk. Preserve the original text. |
| FR6 | Must | History with explicit consent | Require a session based on Google sign-in and consent=true. Only the owner may access history. Omit text and URLs from all fields, including reasons, unless store_text=true. |
| FR7 | Must | Delete or expire a saved check | Delete after 30 days or earlier at the owner’s request. Remove linked feedback in the same transaction. Return 404 on later reads or access by another user. |
| FR8 | Should | Result feedback | Only the signed-in owner can submit feedback on a saved check. Keep feedback separate from expert labels and out of automatic training. |
| FR9 | Must | Analysis version tracking | Saved results include algorithm version, timestamp and response schema version. |
| FR10 | Should | Telegram wrapper | If enabled, verify initData signatures server-side; reject forged or expired data. |


# 6 Non-functional requirements

| ID | Priority | Measure | Conditions and acceptance |
| --- | --- | --- | --- |
| NFR1 | Must | Local analysis p95 ≤ 2 s | 1000 requests after warm-up, 10 concurrent clients, 100-2000 characters; record CPU/RAM and versions. Not measured yet. |
| NFR2 | Must | Timeout ≤ 5 s | Limit analysis to 4 s on the server. At 5 s the client stops waiting. Show unavailability and offer retry without a risk verdict. |
| NFR3 | Must | Data minimisation | No history on analysis. No raw text or URLs in logs. Test stored fields, logs and responses with unique markers and both content consent settings. |
| NFR4 | Must | User isolation | Reject API reads/deletions of another user's history; keep secrets outside the repository. |
| NFR5 | Must | Reproducibility | Clean installation from lock files and README test commands; record model versions and split manifest. |
| NFR6 | Must | Quality by language | Report precision, recall, F1 and confusion matrices separately for RU and KZ; identify mixed-language messages. |
| NFR7 | Should | Interface clarity | 4 of 5 participants complete a check unassisted; report actual counts and comments without population-wide generalisation. |

## Result wording policy

Internal categories are high, suspicious and low_signal. User-facing labels are "High risk", "Suspicious indicators" and "No clear risk indicators detected". Service failures have a separate state. The original "safe" label is replaced because classification errors are unavoidable. Do not display numerical probabilities until calibration has been validated.


# 7 Architecture and use cases

## System context

A user copies an email into the web form. FraudShield receives only the pasted content, including any sender or subject lines the user included. It has no access to the inbox, attachments or private chats. Local analysis runs on the FraudShield server. The browser sends the input over HTTPS.

Only users who choose to sign in interact with Google. They can then save individual results with consent, view history and delete saved checks. A Google account is optional for analysis.

The context diagram is available as `diagrams/context.mmd` and `diagrams/context.pdf`.

## Main flow UC1

The client checks length and sends the text to POST /checks/analyze. The server validates the original input, normalises it for analysis and extracts visible URLs. The analyser combines text and URL signals without fetching a page or contacting a reputation provider. The client displays reasons and advice in the selected language.

A completed check creates no history. If the analyser fails or exceeds 4 s, the API returns 503. If the client receives no response within 5 s, it offers retry without a verdict. Neither failure produces a low_signal result.

## Evaluation boundary

The team will evaluate versioned models on a separate corpus cleared for research use. Only a selected model or rule set enters the service. Anonymous submissions, saved checks and user feedback do not feed the training corpus automatically.


# 7 Use case diagram

The use cases are available as `diagrams/usecase.puml` and `diagrams/usecase.pdf`.

| Use case | Precondition | Success / exception |
| --- | --- | --- |
| UC1 Check | Pasted email, 1–5,000 characters. No account required. | FR1–3. Return an assessment or an error without a verdict. |
| UC2 Explanation | A completed check | FR4–5. Show indicators and advice in RU or KZ. Explain the limits of low_signal. |
| UC3 Save | Google sign-in and consent=true | FR6, FR9. Recompute and save the result for 30 days. Storing the original content requires separate consent. |
| UC4 Manage history | Signed in | FR6–7. List, read or delete own checks. Deletion removes linked feedback. Expired, deleted or foreign records return 404. |
| UC5 Give feedback | Signed in, own saved check | FR8 (Should). Store a verdict separately from expert labels. Reject a missing session with 401 and an inaccessible check with 404. |

A signed-in owner can also use UC1 and UC2 without saving anything. Valid Telegram launch data (FR10) do not grant access to history. The wrapper requires the same Google sign-in for saved checks as the web client.


# 7 Components and data

The component diagram is available as `diagrams/components.mmd` and `diagrams/components.pdf`.

| Entity | Purpose and main fields |
| --- | --- |
| User | id, auth_provider and provider_subject. Identify a Google account by its verified sub claim [28]. |
| Check | id, user_id, created_at, language, risk_level, reasons_json, model_version, schema_version, retention_until, store_text. Only store text and urls_json with separate consent. |
| Feedback | id, check_id, user_id, created_at, verdict and optional comment. Deleting the parent check removes all linked feedback. |
| DatasetItem | Offline only. Track sanitised text, id, language, label, source and date, consent or licence, campaign group, split and annotation version. |

One FastAPI service calls the analyser directly. Only protected routes use the owner’s session for history and feedback. POST /history repeats analysis before writing. If the result changes, the client must show the saved result. History lists never include the message or its URLs.

## History lifecycle

FastAPI verifies the Google ID token before issuing its own session [28]. Saving starts a 30-day period. Reading a record or adding feedback does not extend it. At expiry the API hides the record and rejects further access. A scheduled task deletes expired checks. Both expiry and owner deletion use the same PostgreSQL cascade to remove feedback, including comments.


# 8 Contracts and traceability

## API contract

Proposed /api/v1 contract, revised 31 December 2026. Use UTF-8 JSON over HTTPS. Routes marked “sign-in” require a FraudShield bearer token in the Authorization header.

| Endpoint | Request | Success response |
| --- | --- | --- |
| POST /auth/google | Google ID token in credential. Verify at the server [28]. | 200: session_token and expires_at. No check is saved. |
| DELETE /auth/session (sign-in) | Current session. | 204: invalidate the session. |
| POST /checks/analyze | text: 1–5000 characters. language: ru, kk or auto (default). | 200: request_id, status=completed, risk_level, language, reasons[], urls[], model_version, schema_version, processing_ms. Nothing is stored. |
| POST /history (sign-in) | text and language as above. consent: must be true. store_text: true or false; default false. | 201: saved record with id, created_at, retention_until and result fields. Include text and urls[] only with store_text=true. |
| GET /history (sign-in) | limit: 1-50, default 20. offset: default 0. | 200: items[] and total; only the owner's records, newest first, without message text or URLs. |
| GET /history/{id} (sign-in) | Record id in the path. | 200: one saved record; text and urls[] only if store_text was true. |
| DELETE /history/{id} (sign-in) | Record id in the path. | 204 after deleting the check and its feedback. Later reads return 404. |
| POST /feedback (sign-in) | check_id: own saved record. verdict: correct, incorrect or unsure. comment: optional, up to 500 characters. | 201: id, created_at. Does not change the reference label. |

## Field rules

- Count text in Unicode code points before normalisation. Reject whitespace-only input.
- risk_level is high, suspicious or low_signal. Do not return uncalibrated probabilities.
- reasons[] has a code, description and advice in ru and kk. It may be empty for low_signal.
- urls[]: raw, host and flags[]. Flags are missing_scheme, idn, ip_address, userinfo and malformed; host is null for a malformed address. The service never opens a link.
- POST /history recomputes the result. Missing or false consent returns 422 invalid_input (field consent, rule consent_required). Unless store_text=true, omit text and URLs from saved fields, reasons and the 201 response.
- retention_until = created_at + 30 days in UTC. Exclude expired checks from list items and totals.

## Error model

Errors contain request_id, status and error. The error object has code, message and, for invalid input, fields[] with name and rule. Use unavailable for 5xx and error for 4xx. Omit risk_level. Keep input out of error bodies and logs. The client displays each code in RU or KZ.

| HTTP status and code | When | What the client does |
| --- | --- | --- |
| 401 not_authenticated | Google sign-in fails verification or a protected request lacks a valid session. | Offers sign-in; checking stays available. |
| 404 not_found | Treat missing, expired, deleted and other users’ records identically, including for feedback. | Says the record is not available and refreshes the list. |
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
| FR1, FR5 | Web + API | T1 checks blank input, length limits, Unicode and language switching. |
| FR2 | URL analyser | T2 checks URL parsing, malformed input and the absence of network requests. |
| FR3, FR4 | Analyser + UI | T3 covers response fields, reasons and service failure. |
| FR6–9, NFR3–4 | API + PostgreSQL | T4 covers login, consent, versions, ownership, expiry, feedback deletion and log privacy. |
| NFR1-2 | API + analyser | T5 measures load and timeout on documented hardware. |
| NFR5–6 | Build + offline evaluation | T6 covers clean setup, fixed split and metrics by language and class. |
| NFR7 | Web interface | T7 records five unassisted attempts and errors. |
| FR10 | Optional wrapper + API | T8 checks launch data on the server if enabled. |


# 9 UX and mockups

![Checking, result and unavailable-state mockups](../prototype/mockups.png)

The revised mockups illustrate an anonymous check, a high-risk result and a service failure. The editable source is in `prototype/mockups.svg`.

## Key interactions

The counter starts at 0 / 5000 and tracks Unicode code points before normalisation. Disable Check for blank or over-limit input and while a request is running. The user can check an email without an account. The service saves nothing to history unless the user signs in and explicitly opts in.

A copied button can lose its destination. If no URL is visible, explain this limitation. For a low-signal result, display “This does not guarantee safety. Verify the sender through an official channel.” A service error provides no risk assessment.

Show the expiry date before saving. Explain that early deletion and automatic expiry remove feedback too. Only the owner may comment on an active saved check. Saving grants no research consent.

## Earlier walkthrough

According to the 14 December 2026 records, all five participants completed the earlier walkthrough unaided (NFR7). The revised screens have yet to be tested. The team proposed automatic RU/KZ language selection, supplementary colour badges and official bank or 1414 contact details. See `prototype/wireframes.md` for the interaction specification.


# 10 Verification and evaluation protocol

## Data and annotation

The pilot targets 600 anonymised emails. For each language, Russian (RU) and Kazakh (KZ), the team aims to collect 150 phishing and 150 legitimate emails. If fewer authentic examples are available, report the actual totals and uncertainty. Keep synthetic cases outside the evaluation set.

Sources: lawfully available public corpora; voluntary anonymised examples; controlled artificial examples for unit tests, labelled as synthetic. Remove identifiers and secret codes. Retain language, date, campaign and URL signals; do not automatically open malicious links.

For this pilot the positive label, fraud, means a phishing email. The negative label means legitimate mail. Review uncertain cases separately. Two annotators independently label the first 100 examples, discuss disagreements and refine guidelines. Keywords and suspicious URLs are evidence for annotation, not automatic proof of the true class. Keep advertising spam separate from fraud.

## Splits and baselines

After deduplication, create approximately 60/20/20 train/validation/test splits grouped by campaigns and domains, with language balance. Copies of the same template or campaign must not cross splits. Record the seed, identifiers and configuration hash. Select thresholds on validation only. If dates permit, additionally evaluate a later time slice.

B0 applies deterministic text and URL rules. B1 uses logistic regression and is the primary experiment for RQ2. B2 is an optional multilingual encoder. Its availability does not affect the B1 experiment.

Train three B1 variants on the same split. B1-T uses word and character TF-IDF after replacing every visible URL with a common token. B1-U uses only structural URL features. B1-TU combines the same masked text features with the same URL features. Retain emails without links and use an all-zero URL vector for them.

Fit the shared TF-IDF vocabulary and weights on training data only. Apply the same tuning procedure to each variant. Freeze thresholds on validation data. On the same test emails, subtract B1-T scores from B1-TU scores separately for RU and KZ. This measures the effect of URL structure beyond the presence of links. B1-U is a control.

Record URL visibility and truncation by language. Where the original is available with consent, distinguish a lost hyperlink from an email that had no link. Otherwise mark the original link status unknown. Keep these messages in the main evaluation and report results by visible URL availability.

The existing plan in tests/verification_plan.md (DIP-8) covers annotation and disagreement handling, campaign-grouped splits, training-only preprocessing, frozen validation thresholds, per-language metrics and uncertainty, and planned checks T1–T8 (T8 is conditional). At the nominal 60/20/20 split, each language has approximately 30 fraudulent and 30 legitimate test messages; results will be pilot evidence with limited precision, not a broad performance guarantee. This protocol awaits team and supervisor review; no execution results are claimed.


# 10 Metrics and acceptance criteria

| Verification | Metric and procedure | Provisional criterion |
| --- | --- | --- |
| Detection | Fraud precision, recall and F1; macro-F1; confusion matrix, sample sizes and 95% CI; separately for RU/KZ. | Target recall ≥ 0.85 and FPR ≤ 0.10 per language. Agree thresholds; no results measured yet. |
| Uncertainty | Share of suspicious responses and coverage; compute FPR/recall across binary decisions and report the threshold. | Do not conceal difficult cases by excluding them; report abstention separately. |
| Latency | p50/p95/p99 and error rate; 1000 requests, 10 clients, local analysis, fixed CPU/RAM and versions. | NFR1: p95 ≤ 2 s; timeout ≤ 5 s. |
| Privacy and API | History isolation, deletion, no raw text in logs; HTML and instruction-injection attempts. | Mandatory T1-T4 checks pass; the analyser does not open links. |
| User flow | 5 volunteers; unassisted completion, task time and warning comprehension. | 4/5 complete a check; disclose all errors and small-sample limitations. |
| Comparison | B1-TU minus B1-T for recall, FPR and F1 by language. Use the same campaign bootstrap samples for both variants to obtain 95% intervals. | Report both gains and losses. Include B1-U and B0 for context. B2 is optional. |

## Reporting results

Report configurations, dataset composition, thresholds, metrics and limitations. The team has yet to measure local detection quality. The targets above apply separately to each language.

With 30 legitimate test emails in one language, three false alarms give an observed FPR of 10%. A fourth raises it to 13.3%. Report the count and confidence interval alongside each rate. Precision on a balanced pilot depends on its class mix and may differ in everyday use [11].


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

The `pre-defense-1` tag identifies the first pre-defense snapshot for the 24 October 2026 deadline. Keep its attachments together. This December revision leaves that snapshot unchanged. Supervisor approval requires separate evidence.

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

## Local context and research

Sources [1] and [22]–[27] were accessed on 26 December 2026. Sources [18]–[21] and [28] were checked on 31 December 2026.

[1] Akimat of Tselinograd District, Kazakhstan, “[«Закон и порядок» и защита цифровых прав граждан на уровне Конституции: в Казахстане число кибер-мошенничеств сократилось на 40%, потерпевшим возмещено 5,9 млрд теңге](https://www.gov.kz/org/aqmola-selinograd/press/news/details/1308837?lang=ru),” Gov.kz, Oct. 12, 2026 (in Russian).

[2] O. Amaral Cejas, Y. Guo, and Q. Tang, “[Large-Scale Multilingual SMS Fraud Detection For Telecom Networks](https://aclanthology.org/2026.nlpaics-1.7/),” in Proc. 2nd Int. Conf. Natural Language Processing and Artificial Intelligence for Cyber Security (NLPAICS), Alicante, Spain, 2026, pp. 64-73.

[3] F. D. M. A. Ali, S. M. Saide, R. Sousa-Silva, and H. Lopes Cardoso, “[MOZ-Smishing: A Benchmark Dataset for Detecting Mobile Money Frauds](https://aclanthology.org/2025.africanlp-1.23/),” in Proc. 6th Workshop on African Natural Language Processing (AfricaNLP), Vienna, Austria, 2025, pp. 158-166. [doi: 10.18653/v1/2025.africanlp-1.23](https://doi.org/10.18653/v1/2025.africanlp-1.23).

[4] M. Togmanov et al., “[KazMMLU: Evaluating Language Models on Kazakh, Russian, and Regional Knowledge of Kazakhstan](https://aclanthology.org/2025.acl-long.701/),” in Proc. 63rd Annual Meeting of the Association for Computational Linguistics, Vienna, Austria, vol. 1, 2025, pp. 14403-14416. [doi: 10.18653/v1/2025.acl-long.701](https://doi.org/10.18653/v1/2025.acl-long.701).

[5] Y. Radolda, R. Muratkhan, A. Shaikhanova, D. Satybaldina, and G. Abisheva, “[A safety-constrained platform for multilingual phishing simulation and hybrid detection across mobile and email channels in English, Russian, and Kazakh](https://www.sciencedirect.com/science/article/pii/S1877050926030097),” Procedia Computer Science, vol. 290, pp. 101-108, 2026. [doi: 10.1016/j.procs.2026.08.373](https://doi.org/10.1016/j.procs.2026.08.373).

[6] N. V. Boldyrikhin and E. A. Yadrets, “[Detection of phishing emails using recurrent neural networks](https://cyberrus.info/wp-content/uploads/2025/08/vokib-2025-4-st15-s134-141.pdf),” Voprosy Kiberbezopasnosti, no. 4 (68), pp. 134-141, 2025 (in Russian). [doi: 10.21681/2311-3456-2025-4-134-141](https://doi.org/10.21681/2311-3456-2025-4-134-141).

[7] M. A. Uddin, M. Mahiuddin, and I. H. Sarker, “[An explainable transformer-based model for phishing email detection: A large language model approach](https://www.sciencedirect.com/science/article/pii/S1389128626000733),” Computer Networks, vol. 277, Art. no. 112061, Mar. 2026. [doi: 10.1016/j.comnet.2026.112061](https://doi.org/10.1016/j.comnet.2026.112061).

[8] B. Craven, M. Chano, and T. Hayajneh, “[Reassessing Machine Learning for Phishing Email Detection: Data Leakage, Cross-Dataset Performance, and False Positives](https://www.mdpi.com/1999-5903/18/12/653),” Future Internet, vol. 18, no. 12, Art. no. 653, 2026. [doi: 10.3390/fi18120653](https://doi.org/10.3390/fi18120653).

# References continued

## Research and datasets

[9] R. Meléndez, M. Ptaszynski, and F. Masui, “[Comparative Investigation of Traditional Machine-Learning Models and Transformer Models for Phishing Email Detection](https://www.mdpi.com/2079-9292/13/24/4877),” Electronics, vol. 13, no. 24, Art. no. 4877, 2024. [doi: 10.3390/electronics13244877](https://doi.org/10.3390/electronics13244877).

[10] L. M. Lopez Mamani and M. J. Ibarra-Cabrera, “[Cross-Dataset Reliability Evaluation of Spanish Phishing-Email Detectors Under Distribution Shift](https://www.mdpi.com/2624-800X/6/6/213),” Journal of Cybersecurity and Privacy, vol. 6, no. 6, Art. no. 213, 2026. [doi: 10.3390/jcp6060213](https://doi.org/10.3390/jcp6060213).

[11] G. Ho et al., “[Detecting and Characterizing Lateral Phishing at Scale](https://www.usenix.org/conference/usenixsecurity19/presentation/ho),” in Proc. 28th USENIX Security Symp., Santa Clara, CA, USA, 2019, pp. 1273-1290.

[12] D. Timko and M. L. Rahman, “[Smishing Dataset I: Phishing SMS Dataset from Smishtank.com](https://arxiv.org/abs/2402.18430),” in Proc. 14th ACM Conf. Data and Application Security and Privacy (CODASPY), Porto, Portugal, 2024, pp. 289-294. [doi: 10.1145/3626232.3653282](https://doi.org/10.1145/3626232.3653282).

[13] A. Nahapetyan et al., “[On SMS Phishing Tactics and Infrastructure](https://bradreaves.net/publication/npc%2B24/npc%2B24.pdf),” in Proc. IEEE Symp. Security and Privacy, San Francisco, CA, USA, 2024, pp. 1-16. [doi: 10.1109/SP54263.2024.00169](https://doi.org/10.1109/SP54263.2024.00169).

[14] S. Hosseinpour and S. Das, “[POSTER: A Multi-Signal Model for Detecting Evasive Smishing](https://arxiv.org/abs/2505.18233),” in Proc. 18th ACM Conf. Security and Privacy in Wireless and Mobile Networks (WiSec), Arlington, VA, USA, 2025, pp. 292-293. [doi: 10.1145/3734477.3736147](https://doi.org/10.1145/3734477.3736147).

[15] M. R. Islam, M. M. Islam, M. S. Afrin, A. Antara, N. Tabassum, and A. Amin, “[PhishGuard: A Convolutional Neural Network-Based Model for Detecting Phishing URLs with Explainability Analysis](https://arxiv.org/abs/2404.17960),” arXiv preprint, arXiv:2404.17960, 2024. [doi: 10.48550/arXiv.2404.17960](https://doi.org/10.48550/arXiv.2404.17960).

[16] A. Conneau et al., “[Unsupervised Cross-lingual Representation Learning at Scale](https://aclanthology.org/2020.acl-main.747/),” in Proc. 58th Annual Meeting of the Association for Computational Linguistics, online, 2020, pp. 8440-8451. [doi: 10.18653/v1/2020.acl-main.747](https://doi.org/10.18653/v1/2020.acl-main.747).

[17] T. Almeida and J. Hidalgo, “[SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection),” UCI Machine Learning Repository, dataset, 2011. [doi: 10.24432/C5CC84](https://doi.org/10.24432/C5CC84).

# References for products and technologies

[18] Bitdefender, [Bitdefender Scamio](https://www.bitdefender.com/en-sg/consumer/scamio), [Privacy policy for home users, section 7.8](https://www.bitdefender.com/en-sg/site/view/legal-privacy-policy-for-home-users-solutions). Accessed 31 December 2026.

[19] Norton, [FAQ: Norton Genie](https://support.norton.com/sp/en/us/home/current/solutions/v20230717145233467), [Supported languages](https://support.norton.com/sp/en/gb/home/current/solutions/v202507031211511), [Products Privacy Notice, Norton Genie](https://us.norton.com/privacy/products-privacy-notice). Accessed 31 December 2026.

[20] VirusTotal, [How it works](https://docs.virustotal.com/docs/how-it-works), [Private Scanning](https://docs.virustotal.com/docs/private-scanning), [Scan URL](https://docs.virustotal.com/reference/scan-url), [Public vs Premium API](https://docs.virustotal.com/reference/public-vs-premium-api). Accessed 31 December 2026.

[21] Google, [Google Safe Browsing](https://developers.google.com/safe-browsing), [API v5 overview](https://developers.google.com/safe-browsing/reference). Accessed 31 December 2026.

[22] FastAPI, “[Features](https://fastapi.tiangolo.com/features/),” Official documentation.

[23] scikit-learn, “[Text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction),” Official documentation.

[24] Express, “[Express.js](https://expressjs.com/),” Official documentation.

[25] Microsoft, “[APIs overview](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/apis?view=aspnetcore-10.0),” Microsoft Learn, ASP.NET Core.

[26] PostgreSQL Global Development Group, “[JSON Types](https://www.postgresql.org/docs/current/datatype-json.html),” Official documentation.

[27] Telegram, “[Telegram Mini Apps](https://core.telegram.org/bots/webapps),” Official documentation.

[28] Google, [OpenID Connect](https://developers.google.com/identity/openid-connect/openid-connect), [Verify the Google ID token on your server side](https://developers.google.com/identity/gsi/web/guides/verify-google-id-token). Accessed 31 December 2026.
