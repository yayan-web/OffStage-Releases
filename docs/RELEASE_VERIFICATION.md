# Release verification and provenance — v0.7.6

This page records what can be checked about the **Windows v0.7.6 release** and, equally importantly, what these records do not prove. The machine-readable companion is [the release manifest](../evidence/v0.7.6/release-manifest.json).

## Official artifact

| Item | Value |
|---|---|
| Product / version | OffStage v0.7.6 |
| Official GitHub release asset | `OffStage-v0.7.6.exe` |
| Size | 5,682,688 bytes |
| SHA-256 | `cea481eaa57e68fe0634ee755438c12f3ceb3594aad89f3b9ddede8bd5ab9686` |
| Source repository commit used for the release build | `827e9a3423ed887fff5686fdc7db7004ae212e1b` |
| Authenticode status of the distributed executable | **Not signed** |

The release executable is x86-64 Windows. Microsoft Store distribution is a separate channel; Store delivery is signed/re-served by Microsoft and is not authenticated by the checklist below. The local Store package inspected for this record, `OffStage-0.7.6.0-x64.msix`, was 3,443,920 bytes with SHA-256 `623a002d7c5796fad273352fa39deb0c029949527acc40e5514a1964286735cf` and was also not locally Authenticode-signed. It is a build output, not a second GitHub download.

Download only from the official [GitHub release](https://github.com/yayan-web/OffStage-Releases/releases/tag/v0.7.6), official website or Microsoft Store listing. A mirror can redistribute a file unchanged, but it is not an official channel.

> The executable is not code-signed. Windows SmartScreen or organisation policy may warn about a new unsigned binary. A valid SHA-256 confirms that bytes match this record; it does not independently establish who produced them. Only download from a trusted official channel in the first place.

## Verify the download

PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 .\OffStage-v0.7.6.exe
Get-FileHash -Algorithm SHA256 .\OffStage-v0.7.6.exe | ForEach-Object { $_.Hash.ToLower() }
```

The lowercase hash must equal `cea481eaa57e68fe0634ee755438c12f3ceb3594aad89f3b9ddede8bd5ab9686`. The [checksums file](../evidence/v0.7.6/SHA256SUMS) contains only the public GitHub release artifacts covered by the provenance attestation.

## GitHub artifact attestation

The official release asset is intended to have a **GitHub build-provenance attestation**. A Sigstore bundle and the verified run reference are retained under [`evidence/v0.7.6/`](../evidence/v0.7.6/). With GitHub CLI installed:

```powershell
gh attestation verify .\OffStage-v0.7.6.exe --repo yayan-web/OffStage-Releases
```

Check that the verified subject digest is the SHA-256 above and that the signer identity is the `yayan-web/OffStage-Releases` repository's GitHub Actions workflow, not a personal fork or an arbitrary uploader. The downloaded bundle is a convenience copy; GitHub's attestation store is the source of trust. An attestation **binds the published bytes to the official repository's workflow identity** and records when that workflow saw them. It is not a code review, a malware guarantee, a statement that the source repository is open source, or proof that the original compiler ran on an uncompromised machine. It should not be described as an independent audit or a SLSA source-provenance certification.

If no verified attestation can be retrieved, treat that claim as unconfirmed rather than substituting a checksum for it.

## Software bill of materials and licence notices

- [Normalized CycloneDX 1.5 SBOM](../evidence/v0.7.6/offstage-rust-v0.7.6.cdx.json), SHA-256 `aaae67e32b5011501da9c43ef7dfc5c8a4f6677067ed57415ddc253359aa7707`: 182 Rust crate components and 183 dependencies, scoped to `x86_64-pc-windows-gnu`. It was generated from the Cargo dependency graph with Cargo CycloneDX, then normalized (stable identifiers, timestamp and JSON ordering, target metadata, source commit and binary hash).
- [Human-readable component table](THIRD_PARTY_NOTICES.md): names, versions and reported SPDX licence expressions taken from that SBOM. It is an inventory, not a legal opinion. Dependencies are **not all MIT**; MIT, Apache, Unicode, OFL, BSD, Zlib, BSL, MPL and other reported terms have to be respected. The SBOM does not replace the upstream licence texts or cover every Microsoft/Windows/tooling component.
- [Checksums](../evidence/v0.7.6/SHA256SUMS) cover the public executable and the SBOM.

## Source and independent rebuild

The source repository is private-source, not open source: access and rights are governed by [COPYRIGHT.md](../COPYRIGHT.md). The source-available code was checked at commit `827e9a3423ed887fff5686fdc7db7004ae212e1b`.

A **clean independent release build succeeded** from that checkout in a separate target directory, fully offline, with Rust/Cargo 1.100.1, `rustc` commit `20ddd01716a87c0fcf06ae4752d85a4abc15bcdf`, and a relocated GNU toolchain (GCC 13.2.0 implementation, binutils 2.46.1). This is useful buildability evidence and was run separately from the published artifact.

The rebuilt executable was **not byte-identical** to the published one: rebuilt size 5,679,104 bytes, SHA-256 `3809fdcbd8c2dae6291b5cb9605e080c70742bb20baff7a985dea0013ecb90ca`, versus 5,682,688 bytes and the hash above for the official asset. Accordingly, this release is **not claimed to be bit-for-bit reproducible**, and the rebuild is not presented as reproducing the published digest. The difference can reflect the local toolchain/temporary-prefix environment and link/layout metadata; it has not been attributed solely to one cause. Source-level review or further reproducible-build work would be required before claiming the two binaries are equivalent.

## What this evidence package is not

It is not a software copyright registration, a registered-trademark grant, a patent clearance search, a penetration test, a commercial code-signing certificate or an independent security audit. No such status is claimed. See [TRADEMARKS.md](../TRADEMARKS.md) and [SECURITY.md](../SECURITY.md) for those separate policies.

_Record compiled 2026-12-29 (Asia/Shanghai)._
