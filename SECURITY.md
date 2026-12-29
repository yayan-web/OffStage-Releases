# Security policy

## Supported versions

Security fixes are provided for the latest official OffStage release only. As of this policy, that is **v0.7.6**. Older builds and modified or repackaged copies are unsupported; an upstream report may still help us understand a problem affecting the current version.

## Report a vulnerability privately

Please use GitHub's **private vulnerability reporting** on this repository: open the [Security tab](https://github.com/yayan-web/OffStage-Releases/security) and choose **Report a vulnerability**. If that option is unavailable, open a minimal issue asking the maintainer to arrange a private channel; do not put exploit details, secrets or another person's private data in a public issue.

Useful reports include:

- affected OffStage version and download channel;
- Windows version and architecture, plus relevant capture/recording software when applicable;
- the security or privacy boundary that can be crossed and why it matters;
- clear reproduction steps or a minimal proof of concept;
- any suggested mitigation.

Redact screen contents, window titles, usernames, tokens, passwords and other personal data. Never attach malware, real credentials, or captured material you are not authorised to share.

## Scope and documented limits

In scope: defects in the official executable or embedded helper that bypass an intended protection or restoration property, unsafe ownership handling, unintended persistent changes after restore/exit, or a vulnerability in official delivery/documentation automation that could misrepresent a release.

Out of scope by itself: the unsigned-build SmartScreen warning; the limitations and non-zero-frame timing already described in the README; kernel-level recording, cameras, administrators or malware that can already control the machine; a capture application deliberately ignoring Windows display affinity; or a request to bypass a third party's security controls. A non-security bug can be reported in [issues](https://github.com/yayan-web/OffStage-Releases/issues).

OffStage is privacy for screen sharing and screenshots, **not a security boundary or a guarantee against a compromised computer**.

## What to expect

We aim to acknowledge a good-faith private report within three business days, but this is a best-effort project and no response time, fix deadline or bug bounty is promised. Please allow up to 90 days for coordinated disclosure, or agree another date with the maintainer. If a defect is actively being exploited, say so in the private report so we can prioritise a shorter embargo.

Test only your own systems or systems for which you have permission. Do not access other people's data, disrupt services, launch denial-of-service or social-engineering attacks, or use non-public third-party secrets. Good-faith research that follows this policy will not be treated by the maintainer as a matter to pursue, but this policy cannot bind third parties or create rights beyond applicable law.

_Last updated: 2026-12-29._
