# Interaction design specification

Status: design mockups, not an implemented application. See report section 9.

![Checking, result and error screens](mockups.png)

[Editable vector source](mockups.svg). These three screens are restored from the original report at commit e332442. Text and geometry are preserved; they are illustrative, not screenshots of a working application.

## Checking screen
Title, RU/KZ language selector, privacy note, 1-5000 character input and analyse button. History is off by default. Disable the button while a request is running.

## Result screen
Text risk category, specific indicators and advice, and a new-check button. Colour is supplementary. Absence of indicators does not guarantee safety. Saving requires sign-in and separate consent.

## Error screen
Explain that analysis is unavailable and offer retry. Do not show a green checkmark or substitute a safe result after a service failure.

## History
Show only the owner's records, date, result, details and deletion. Confirm deletion. The provisional 30-day retention period requires approval.

## States and accessibility
Cover empty input, length limit, long content, line breaks, timeout and repeated requests. Support keyboard use and focus. Static mockup walkthroughs with 5 participants (`P1`–`P5`, `evidence/user_discussions_summary.md`) achieved 5/5 unassisted completion (`NFR7`) and identified three UX refinements: auto-detect `RU`/`KZ` on first open (no English default), add supplementary colour-coded risk badges, and show official Kazakhstan bank/`1414` contact numbers on the result screen. A Kazakh speaker must still review final Kazakh UI wording (`DIP-7`).
