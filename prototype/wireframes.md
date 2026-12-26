# Interaction design specification

Status: design mockups, not an implemented application. See report section 9.

![Checking, result and error screens](mockups.png)

[Editable vector source](mockups.svg). This revision updates the screens originally restored from commit e332442. The anonymous flow is shown in English to illustrate the layout.

## Checking screen
Show the RU/KZ language selector and “Paste an email to check”. Start the counter at 0 / 5000. Count Unicode code points before normalisation. Disable Check for blank input, more than 5,000 characters or a pending request. Explain that no sign-in is needed and checks are never saved automatically.

## Result screen
Show a text risk category, specific indicators, advice and a new-check button. Colour is supplementary. A lack of indicators cannot guarantee safety. A link behind a button may be missing from copied text.

## Error screen
Explain that the service could not assess the email and offer Retry. Never present a failure as a safe result.

## History and feedback
Saving requires sign-in and explicit consent. Show only the owner's records, dates, results, details and deletion controls. Confirm deletion. The provisional 30-day retention period requires approval.

Offer feedback only on the signed-in user's own saved check. Submit the saved record ID as check_id. An anonymous check has no saved record ID. Feedback must leave reference labels unchanged.

## States and accessibility
Cover empty input, length limit, long content, line breaks, timeout and repeated requests. Support keyboard use and focus. Walkthroughs of the earlier mockups with 5 participants (`P1`–`P5`, `evidence/user_discussions_summary.md`) achieved 5/5 unassisted completion (`NFR7`) and identified three UX refinements: auto-detect `RU`/`KZ` on first open (no English default), add supplementary colour-coded risk badges, and show official Kazakhstan bank/`1414` contact numbers on the result screen. A Kazakh speaker must still review final Kazakh UI wording (`DIP-7`).
