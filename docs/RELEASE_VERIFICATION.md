# Release verification and provenance — v0.8.0

This page records what can be checked about the **Windows v0.8.0 release** and what these records do not prove. The machine-readable companion is [the release manifest](../evidence/v0.8.0/release-manifest.json).

## Official artifact

| Item | Value |
|---|---|
| Product / version | OffStage v0.8.0 |
| Official GitHub release asset | `OffStage-v0.8.0.exe` |
| Size | 5,741,568 bytes |
| SHA-256 | `ece380e76e855109104986c0e2222df398f4df6d051d969f20fcfbccff4907a6` |
| Authenticode status of the distributed executable | **Not signed** |

The release executable is x86-64 Windows. Microsoft Store delivery is a separate channel with its own package and signing process; this record does not assert that v0.8.0 is available through the Store.

Download only from the official [GitHub release](https://github.com/yayan-web/OffStage-Releases/releases/tag/v0.8.0), the official website, or the Microsoft Store listing for Store builds. A mirror can redistribute a file unchanged, but it is not an official channel.

> The executable is not code-signed. Windows SmartScreen or organisation policy may warn about a new unsigned binary. A valid SHA-256 confirms that bytes match this record; it does not independently establish who produced them. Only download from a trusted official channel in the first place.

## Verify the download

PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 .\OffStage-v0.8.0.exe
Get-FileHash -Algorithm SHA256 .\OffStage-v0.8.0.exe | ForEach-Object { $_.Hash.ToLower() }
```

The lowercase hash must equal `ece380e76e855109104986c0e2222df398f4df6d051d969f20fcfbccff4907a6`. The [checksums file](../evidence/v0.8.0/SHA256SUMS) covers the public GitHub release executable and the SBOM.

## GitHub artifact attestation

The release repository's GitHub Actions workflow (`.github/workflows/release-attestation.yml`) ran successfully when the release was published on 2027-01-02. [Workflow run 53283094285](https://github.com/yayan-web/OffStage-Releases/actions/runs/53283094285) downloaded the public `OffStage-v0.8.0.exe`, verified it against `evidence/v0.8.0/SHA256SUMS`, and submitted its digest for GitHub build-provenance attestation. At publication time GitHub's attestations API returned one attestation for `sha256:ece380e76e855109104986c0e2222df398f4df6d051d969f20fcfbccff4907a6`. The signed attestation bundle is retained for 90 days as a workflow artifact. Verify it with:

```powershell
gh attestation verify .\OffStage-v0.8.0.exe --repo yayan-web/OffStage-Releases
```

Check that the verified subject digest is the SHA-256 above and that the signer identity is the `yayan-web/OffStage-Releases` repository's GitHub Actions workflow. An attestation binds the published bytes to that workflow identity; it is not a code review, a malware guarantee, a statement that the source repository is open source, or proof that the original compiler ran on an uncompromised machine. The successful workflow run and the attestation's availability in GitHub's API were checked for this record; the `gh attestation verify` command was not run in the release environment. If no verified attestation can be retrieved, treat the claim as unconfirmed. Do not treat a checksum as a substitute for an attestation.

## Software bill of materials and licence notices

- [Normalized CycloneDX 1.5 SBOM](../evidence/v0.8.0/offstage-rust-v0.8.0.cdx.json), SHA-256 `51809e62b5091174e91964b128bfd7cf3d98a04178e6f1d13e805c2dba1521ca`: 182 Rust crate components and 183 dependency entries for the `x86_64-pc-windows-gnu` target. The resolved dependency graph is unchanged from v0.7.6; the v0.8.0 record refreshes the root component, release identifiers, timestamp and binary digest, and states that derivation in the SBOM itself. It is not presented as a fresh `cargo-cyclonedx` run.
- [Human-readable component table](THIRD_PARTY_NOTICES.md): names, versions and reported SPDX licence expressions taken from that SBOM. It is an inventory, not a legal opinion. Dependencies are **not all MIT**; MIT, Apache, Unicode, OFL, BSD, Zlib, BSL, MPL and other reported terms have to be respected. The SBOM does not replace the upstream licence texts or cover every Microsoft/Windows/tooling component.
- [Checksums](../evidence/v0.8.0/SHA256SUMS) cover the executable and the SBOM.

## Source and build

The source repository is source-available, not open source: access and rights are governed by [COPYRIGHT.md](../COPYRIGHT.md). The release tag `v0.8.0` identifies the source tree used to build this executable.

The executable was built locally with Rust/Cargo 1.100.1 (`rustc` commit `20ddd01716a87c0fcf06ae4752d85a4abc15bcdf`) and the x86_64-pc-windows-gnu toolchain. **No separate clean rebuild was performed for this record**, and no bit-for-bit reproducibility claim is made. Verification before release covered the full automated test suite and manual UI smoke checks; those are development checks, not an independent audit.

## What this evidence package is not

It is not a software copyright registration, a registered-trademark grant, a patent clearance search, a penetration test, a commercial code-signing certificate or an independent security audit. No such status is claimed. See [TRADEMARKS.md](../TRADEMARKS.md) and [SECURITY.md](../SECURITY.md) for those separate policies.

_Record compiled 2027-01-02 (Asia/Shanghai)._
