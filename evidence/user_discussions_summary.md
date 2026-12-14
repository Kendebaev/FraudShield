# User Discussions Summary & Requirement Impact (DIP-2)

**Date:** 2026-12-14  
**Participants:** 5 anonymised participants (`P1`–`P5`), ages 20–50, Kazakhstan audience (2 RU-preferred, 3 KZ-preferred / bilingual).  
**Individual records:** [P1.md](discussions/P1.md), [P2.md](discussions/P2.md), [P3.md](discussions/P3.md), [P4.md](discussions/P4.md), [P5.md](discussions/P5.md).

## 1. Participant overview

| Code | Age | Audience category | Preferred UI | Recent scam channel | Mockup task (NFR7) |
| --- | --- | --- | --- | --- | --- |
| P1 | 40 | Working adult / banking-app user | RU (KZ needed for family) | WhatsApp (Kazpost) | Unassisted (3/3) |
| P2 | 29 | Office worker / corporate email user | RU (KZ needed for family) | Work email (eGov/tax) | Unassisted (3/3) |
| P3 | 50 | Older adult, limited digital experience | KZ (mandatory) | WhatsApp (1414/pension) | Unassisted (3/3, initial EN friction) |
| P4 | 35 | Working parent / banking-app user | KZ + RU (bilingual) | WhatsApp (Kaspi loan) | Unassisted (3/3) |
| P5 | 20 | University student | KZ + RU (bilingual) | Telegram (Wildberries prize) | Unassisted (3/3) |

## 2. Hypothesis validation (H1–H4) and NFR7

| ID | Statement | Outcome | Evidence (n = 5) |
| --- | --- | --- | --- |
| **H1** | Users will manually paste messages | **Partially validated (5/5)** | All 5 are willing to paste suspicious text, provided no personal identifiers (IIN, card numbers, NDA/work data) are stored. Main friction: selecting long text in emails/images on mobile. |
| **H2** | An explanation is more useful than colour alone | **Validated (5/5)** | All 5 rejected colour-only badges and requested plain-language reasons + concrete next steps. All 5 still want colour accents as a *supplementary* visual cue. |
| **H3** | Telegram is preferable to a separate app | **Validated (5/5)** | All 5 preferred a Telegram Mini App over opening a separate browser/website due to daily Telegram usage. |
| **H4** | Most users need check history | **Refuted (0/5)** | 0 of 5 wanted saved check history or were willing to register for it. Requiring sign-in was explicitly cited as a barrier to trust and conversion. |
| **Policy** | Conservative `low_signal` wording prevents false safety | **Validated (5/5)** | All 5 interpreted *"No clear risk indicators detected"* conservatively and stated they would still verify via official banking/eGov apps. |
| **NFR7** | ≥ 4/5 complete mockup check unassisted | **Met on static mockups (5/5)** | All 5 understood the input, result, and 503-unavailable screens without assistance, but all 5 flagged the English default UI as a usability defect. |

## 3. Requirement and design decisions

1. **Keep anonymous, zero-registration analysis as the mandatory default (`FR1`, `FR6`, `NFR3`).** Because `H4` was refuted (0/5), registration and check history remain strictly optional (`opt-in`) supporting features (per supervisor feedback) and must never gate core message checking.
2. **Retain Telegram Mini App (`FR10`) alongside the web interface.** Even with the supervisor-recommended primary focus on phishing emails, 5/5 respondents preferred Telegram Mini App access; the web SPA remains primary for desktop/email users while sharing the UI bundle with the Mini App wrapper.
3. **Auto-detect RU/KZ UI language on first launch (`FR5`, `NFR7`).** Remove English as the default initial screen language; detect `ru`/`kk` from browser locale or Telegram `initData`, while preserving an explicit `RU | KZ` toggle.
4. **Enhance result screen affordances (`FR4`, `NFR7`).** Keep structured text reasons and actionable advice as primary content, add supplementary colour-coded risk badges (never colour-only), and include a static reference block of official Kazakhstan contacts (`1414`, major banks' official channels) so users can verify safely without searching untrusted links.
5. **Document high-demand items as Post-MVP / Future Work.** Screenshot/OCR input (5/5), direct Telegram message forwarding (4/5), external URL reputation/domain-age checks (1/5), and scam caller-number lookup (1/5) remain explicitly outside MVP scope to protect timeline and offline-safety guarantees (`FR2`).
6. **Honest scope note for supervisor discussion (`DIP-9`).** While the diploma focus shifts toward phishing emails (seen in `P2`), 4 of 5 participants' most recent real incidents occurred in WhatsApp or Telegram. The platform's text + offline URL pipeline handles both without violating privacy or scope.

*Note: Findings are based on a small convenience sample (n = 5) and are used for requirement validation rather than population-wide statistical claims.*
