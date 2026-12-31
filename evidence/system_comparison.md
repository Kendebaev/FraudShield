# DIP-5. Evidence for the comparison of four systems

31 December 2026 · [Report, section 4](../docs/report.md#4-comparison-of-existing-systems) · [Reference records 18–21](../docs/references.json)

The comparison covers a user's decision about a suspicious email. Criteria 1–4 concern pasted text, links, screenshots and explanations. Criterion 5 requires measured results on Russian and Kazakh email. Criteria 6–8 cover API access, processing location and what leaves the user’s control. The role of each system is stated separately so that the eighth row measures data handling.

A documented feature is a vendor description. We did not log in, submit a message or run a benchmark. An unverified feature remains an open question. For the two URL interfaces, a question about interpreting an email is outside the scope of this comparison. Uploading an image as a file for a malware scan, for example, would not establish that a service interprets the message pictured in it.

## [18] Bitdefender Scamio

- **1–4, 8.** The [product page](https://www.bitdefender.com/en-sg/consumer/scamio) describes emails, text and links in its introduction, screenshots in its channel descriptions and the sign-in, submission and advice steps under “How does it work?”. These steps support a comparison with the user flow.
- **8. Retention.** Section 7.8 of the [Bitdefender privacy policy for home users](https://www.bitdefender.com/en-sg/site/view/legal-privacy-policy-for-home-users-solutions) sets a maximum of two months from submission for automated processing. Support, feedback and further analysis have purpose-specific periods. Third-party messaging services may apply their own terms.
- **5–7.** This page offers no RU/KZ email test set or scores, developer contract for integrating Scamio into FraudShield, or deployment instructions for running it locally. The chat channels alone cannot answer those questions.

## [19] Norton Genie

- **1–4, 8.** The [FAQ](https://support.norton.com/sp/en/us/home/current/solutions/v20230717145233467) describes pasted messages, screenshots, website inspection and guidance when the result is uncertain.
- **8. Retention.** The Norton Genie section of the [Products Privacy Notice](https://us.norton.com/privacy/products-privacy-notice) specifies 30 days for original submissions, including emails, images and metadata. It gives one year for text processed with tools that remove personal data. Some threat indicators and extracts follow separate retention rules. These periods describe different data categories.
- **5.** The [language note](https://support.norton.com/sp/en/gb/home/current/solutions/v202507031211511) names English, French, German, Japanese and Spanish as its strongest languages. This gives neither a Russian or Kazakh score nor grounds to exclude support for either language.
- **6–7.** The pages describe consumer access. We could not verify a public Genie integration API or a self-hosted edition from them.

## [20] VirusTotal URL scanning

- **1–5.** The [URL submission endpoint](https://docs.virustotal.com/reference/scan-url) takes a URL. [How it works](https://docs.virustotal.com/docs/how-it-works) explains scanner labels and the aggregation of results. The output can inform a link check but cannot assess the intent of surrounding prose from the URL alone.
- **6.** The [API comparison](https://docs.virustotal.com/reference/public-vs-premium-api) lists a public limit of four requests per minute and 500 per day. Commercial use and certain business workflows are restricted. A key alone does not establish suitability for a deployment.
- **7–8.** Standard hosted reports are shared with the community. [Private Scanning](https://docs.virustotal.com/docs/private-scanning) is a separate submission path with different visibility, retention and results. It excludes partner scanner verdicts. It still processes submitted data on VirusTotal infrastructure.

## [21] Google Safe Browsing

- **1–6.** The [service overview](https://developers.google.com/safe-browsing) documents checks against known unsafe resources by threat type and restricts the API to non-commercial use. The unit is the web resource. No inference about an email or a language follows from a match or a miss.
- **7–8.** The [v5 overview](https://developers.google.com/safe-browsing/reference) distinguishes URL searches from hash-prefix searches. A client can maintain local lists and still need network updates or a lookup. The original description of every check as a cloud check was too broad.

## Design decision

The MVP accepts pasted email and parses URL structure inside the application service. A URL may contain a private identifier even if its surrounding text is removed. A future reputation integration would require a separate decision on permitted use, data disclosure, quotas, user consent and failure behaviour. The planned experiment compares FraudShield configurations on the same held-out email. It cannot rank these products.
