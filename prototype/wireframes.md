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
Checking requires no sign-in. Offer Google sign-in when the user chooses history or saving. Cancelling sign-in leaves the anonymous result available. Signing in never saves a check automatically.

Ask for explicit consent to save each result. Provide a separate unchecked option to store the original email and URLs. Explain the 30-day lifetime and display the exact expiry date returned by the server. Show only active records owned by the signed-in user. Explain in the deletion confirmation that the check and all linked feedback, including comments, will be deleted together. Expiry has the same effect. Signing out ends the session and clears the history view.

Offer feedback only on the signed-in user's own saved check. Submit the saved record ID as check_id. An anonymous check has no saved record ID. Feedback must leave reference labels unchanged.

## States and accessibility
Cover empty input, length limit, long content, line breaks, timeout and repeated requests. Support keyboard use and focus. Walkthroughs of the earlier mockups with 5 participants (`P1`–`P5`, `evidence/user_discussions_summary.md`) achieved 5/5 unassisted completion (`NFR7`) and identified three UX refinements: auto-detect `RU`/`KZ` on first open (no English default), add supplementary colour-coded risk badges, and show official Kazakhstan bank/`1414` contact numbers on the result screen. A Kazakh speaker must still review final Kazakh UI wording (`DIP-7`).
