# Verification and model evaluation plan — DIP-8

Status: proposed draft for team and supervisor review. No tests have been executed and no dataset or measured results are claimed. Planned task owner: Askhat Nurlanuly Amirkhanov; implementation and approval remain pending.

## 1. Dataset and annotation

The pilot targets 600 anonymised emails.

| Language | Fraud | Legitimate | Total |
| --- | ---: | ---: | ---: |
| Russian (RU) | 150 | 150 | 300 |
| Kazakh (KZ; API code `kk`) | 150 | 150 | 300 |
| Total | 300 | 300 | 600 |

These are collection targets. Record actual counts and shortfalls before evaluation. Mixed-language messages receive a separate language flag and are reported separately; they do not silently count toward both language targets. Advertising spam is not automatically fraud. Synthetic examples are labelled and used for functional tests, not as evidence of real-world detection quality.

For each item record its identifier, sanitised text, language, source, source date, permission or licence, campaign group, reference label and annotation version. Remove personal identifiers, credentials and verification codes. Do not visit suspicious URLs during collection or testing.

Two team members independently annotate an initial 100-message sample, covering both languages and both proposed classes. Record agreement and disagreements before discussion. Resolve differences using the written labelling rules; retain unresolved items as uncertain and exclude them from supervised training and scored binary evaluation, while reporting their number. Refine the guidelines before labelling the remainder. Record annotator and adjudication provenance for each label. User feedback and model predictions must not automatically become reference labels.

## 2. Splitting and leakage prevention

Target proportions are 60% train, 20% validation and 20% test: approximately 360/120/120 messages if the full pilot is collected. Aim for approximately 90/30/30 items for each language/class combination, but preserve groups even when exact balance is impossible.

1. Remove exact duplicates and inspect near-duplicates before splitting.
2. Group messages from the same campaign, near-identical template or suspicious destination domain. Combine overlapping groups. Generic legitimate service domains alone should not merge unrelated campaigns; document grouping exceptions.
3. Assign whole groups to one split, aiming for language and class balance. If a large group prevents a useful split, collect additional independent groups and disclose the limitation.
4. Record the random seed, item IDs, group IDs, counts and a hash of the split manifest. Check that item and group intersections between splits are empty.
5. Fit TF-IDF vocabulary and other learned preprocessing on training data only. Use validation data for model selection, calibration if attempted, and thresholds.
6. Freeze the test set before selecting the final configuration. Do not tune after seeing test results. Any later exploratory rerun must be identified as such.

If dates and sample coverage permit, add a later-time holdout to assess temporal generalisation. Report it separately from the primary test.

## 3. Baseline comparison

| ID | Approach | Purpose |
| --- | --- | --- |
| B0 | Deterministic text and URL-structure rules | Simple reproducible baseline |
| B1 | Logistic regression with text, URL features or both | Required comparison for RQ2 |
| B2 | Multilingual encoder combined with URL features | Candidate extension, evaluated after B0/B1 |

Use the same frozen split for B0, B1 and any optional B2 run. Record preprocessing, model and dependency versions, configuration, seed and training resources. Mark a missing B2 run as unevaluated.

### Required B1 comparison for RQ2

Extract visible URLs once before masking. Compute structural features locally. Replace each visible URL in the text with the same placeholder. This preserves evidence that a link was present without exposing its characters to the text model.

| Variant | Logistic regression inputs |
| --- | --- |
| B1-T | Word and character TF-IDF of the masked email. Fit the vocabulary and inverse document frequencies on the training partition only. |
| B1-U | Structural URL features alone. Use counts of links and of flags from the URL parser, including missing scheme, IDN, IP address, user information and malformed address. |
| B1-TU | Concatenate the exact B1-T and B1-U feature vectors for each email. |

Keep emails with no visible link in all three variants. They receive an all-zero URL vector. Do not include raw domains, sender identities, campaign IDs or annotations as URL features. Use the same training items, regularisation search space, validation criterion and threshold selection rule for all three fits. Freeze each selected configuration and threshold before scoring.

The primary comparison is B1-TU minus B1-T on the same test emails by language. B1-U is a control. Save paired predictions keyed by the anonymised item ID. Report URL coverage and counts with and without links. A missing B1 variant makes the planned RQ2 comparison incomplete. B2 may repeat the analysis independently.

## 4. Metrics and decision rules

Fraud is the positive class. Report TP, FP, TN and FN, sample counts, fraud precision, recall and F1, macro-F1, and FPR = FP / (FP + TN), separately for RU and KZ. Include a confusion matrix for each language. Report undefined metrics as undefined with their denominators, rather than silently substituting zero.

Provisional targets from the report are recall >= 0.85 and FPR <= 0.10 per language. These require supervisor agreement and are not achieved results. Balanced pilot precision does not estimate precision at real-world fraud prevalence.

Select a binary decision threshold on validation data and freeze it for testing. Keep the UI's `high`, `suspicious` and `low_signal` labels separate from reference classes. Document how UI bands map to the binary decision. Count all scored test items in binary metrics; report the share of `suspicious` responses separately. Do not discard difficult cases to improve scores. Report service failures and evaluation coverage separately; any failure makes the run incomplete and must be resolved before claiming the targets were met.

Report 95% confidence intervals using a documented bootstrap procedure. Resample independent campaign groups, retaining their messages; use the same resampled groups for paired model comparisons and record the seed and number of replicates (proposed: 2,000). Report replicates with undefined denominators and avoid a reliable-comparison claim when too few independent groups remain. Report paired changes in recall, FPR and F1 for B1-TU minus B1-T with 95% intervals by language. Express changes in percentage points. A positive FPR change means more false alarms.

At the nominal split, each language has only about 30 legitimate and 30 fraud test examples. One additional false positive changes FPR by about 3.3 percentage points. Treat results as pilot evidence and report uncertainty; expand the independent test corpus before making broad claims.

## 5. Functional and non-functional checks

All checks below are planned, not executed.

| ID | Procedure and cases | Expected evidence / acceptance |
| --- | --- | --- |
| T1 — input and language | Empty input; 1, 5,000 and 5,001 characters; Cyrillic RU/KZ; mixed-language text; first launch with ru and kk browser locales and manual interface language switching | Reject invalid lengths; accept supported Unicode; preserve original text and display the selected interface language. Verify that the counter starts at 0 / 5000 and counts Unicode code points before normalisation. FR1, FR5. |
| T2 — URL handling | No URL; several URLs; scheme-less address; IDN; IP address; userinfo; malformed address | Match manually specified extraction expectations; malformed input causes no crash; verify no outbound request is made when parsing links. FR2. |
| T3 — response and errors | Successful analysis; analyser unavailable; timeout; response containing HTML-like text | Validate status, category, reasons and model version; render input safely as text; errors never appear as `low_signal` or a green safety result. Check bilingual advice and cautious wording when no signal is present. FR3, FR4, NFR2. |
| T4 — privacy and history | Anonymous check; no consent; explicit consent; another user's history; feedback on own and other saved checks, with and without a session; deletion; inspect logs with a unique synthetic marker | No text persistence without consent. If FR8 is available, verify that feedback on a saved check succeeds for its signed-in owner (201). Expect 401 without a session and 404 for another user’s or deleted check. Keep labels unchanged and raw text out of logs. FR6, FR7, FR8, FR9, NFR3, NFR4. |
| T5 — latency | 1,000 measured requests after a documented warm-up; 10 concurrent clients; 100–2,000 characters; fixed hardware and model | Record CPU/RAM, versions, request mix, p50/p95/p99 and failures; p95 <= 2 s for local analysis; unavailable state by the 5 s timeout. Report successful-request latency alongside failure rate. NFR1, NFR2. |
| T6 — model evaluation | Rebuild in a clean environment with locked dependencies and documented commands. Record model versions and the split manifest. Run B0, B1-T, B1-U and B1-TU on the frozen grouped split. Include B2 if available. Verify identical test IDs and paired metrics by language. | Reproducible split/configuration and results; no leakage; assess provisional targets without claiming unmeasured success. NFR5, NFR6. |
| T7 — usability | Five consenting volunteers complete a message check without assistance and explain the warning | Record completion count, time and misunderstandings; target 4/5 successful completions; explicitly disclose small sample size. NFR7. |
| T8 — optional Telegram wrapper | If FR10 is enabled, supply valid, expired and invalidly signed launch data to the server. Also open the standalone web form. | Only valid, fresh data establish wrapper identity. Reject invalid or expired data server-side. The anonymous web check remains available. Telegram launch data alone cannot access saved history. Record the configured age limit. FR10. |

### API contract cases for T1, T3 and T4

| Case | Action | Expected outcome |
| --- | --- | --- |
| T1a | Submit whitespace only to `POST /api/v1/checks/analyze`. | HTTP 422, `status=error`, `invalid_input`, field `text`, rule `empty`. Omit `risk_level`. Let the user edit the input. |
| T3a | Simulate an analyser exceeding the four-second server limit. | HTTP 503, `status=unavailable`, `analysis_unavailable`. Omit `risk_level` and offer retry. |
| T3b | Simulate no server response for five seconds. | The client displays unavailability and offers retry without a risk verdict. No HTTP status is assumed. |
| T4a | As the owner, submit `POST /api/v1/history` with `consent=true` twice, first omitting `store_text`, then setting it to false. Use distinct synthetic markers in the body, URL host and query for each case. | Both requests return 201 and retain the assessment. Verify that no marker appears in either saved record, including `reasons_json` and `urls_json`, in logs, in the 201 bodies or in subsequent history list and detail responses. |
| T4b | Repeat with fresh markers, `consent=true` and `store_text=true`. | The owner can retrieve the original text and URLs in the detail view. The list and logs contain no markers. A different authenticated user receives 404 for the same record. |
| T4c | POST /history without a session, then with a valid session and missing or false consent. Repeat with consent and compare the saved record with the server reanalysis using a controlled model version. | Expect HTTP 401 with `not_authenticated` without a session. With a valid session and missing or false consent, expect HTTP 422, `status=error`, `error.code=invalid_input` and an entry in `error.fields[]` with `name=consent` and `rule=consent_required`. No rejected request writes a record or returns `risk_level`. On success verify 201, created_at, model_version and schema_version against the server result. |
| T4d | Save checks under two accounts. Attach feedback if enabled. List records, try a foreign read and deletion, then delete as owner before expiry. | Lists contain only owned records. Foreign requests return 404 and leave the record intact. Owner deletion returns 204. Verify the check and its feedback disappear together and unrelated rows survive. Later reads and feedback return 404. |
| T4e | Send distinct text and URL markers through anonymous analysis, input validation failure and analyser failure. Inspect database, logs and error responses. | No history rows. No raw markers in logs or error bodies. Successful anonymous responses may contain extracted URLs. |
| T4f | Use test credentials for valid, expired, wrong-audience and invalidly signed Google ID tokens. Check anonymous analysis with sign-in unavailable. End a valid session with DELETE /auth/session and retry GET /history. | A valid credential yields a FraudShield session (200) and no saved check. Invalid credentials or a revoked session return 401 not_authenticated. Sign-out returns 204. Anonymous analysis remains available. Logs contain no tokens and no pasted email goes to Google. |
| T4g | Use a controlled UTC clock and two checks saved at different times. Include linked feedback when enabled. Read the earlier check just before, exactly at and after created_at + 30 days. Run expiry cleanup. | Access just before expiry succeeds. Reads and feedback never extend retention. At expiry, exclude the check from list and total. Detail, deletion and feedback return 404. Verify cleanup removes the check and linked feedback, including comments, while the newer check survives. |

## 6. Execution records and review

For each executed check record: case ID, date, tester, code commit, environment, input or anonymised fixture ID, expected outcome, actual outcome, pass/fail/blocked status, evidence and linked defect. A proposed plan must not contain pre-filled passing results.

For evaluation additionally retain the dataset/annotation version, split manifest, configurations, per-item predictions without private text, metrics script version, aggregate metrics and limitations. Keep restricted data outside the public repository and describe the access route.

Before running the plan, the team must approve the class definitions, collection feasibility, grouping policy, thresholds and acceptance targets with the supervisor. A second team member reviews this plan and its consistency with report sections 6, 8 and 10. The protocol was introduced in merged PR #2 (https://github.com/Kendebaev/FraudShield/pull/2). Link actual review findings in DIP-8 when available; merging the PR does not establish review or approval. Preparing this document does not establish that data collection, experiments or supervisor approval have occurred.
