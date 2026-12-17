# Resources

This repository supplies encrypted OpenRouter manifests and plain-text lists to other projects. Consumers use stable filenames. Renaming a file can break clients that already use its URL.

## Offline checks

Run `python -B check_resources.py` from a Git checkout with Python 3.10 or later and Git on the path. The [checker](check_resources.py) reads tracked root text files from the working tree and compares version metadata. It never fetches or decrypts a resource. A passing result cannot establish whether a provider accepts a credential.

See the [architecture](architecture.md) and [17 December check results](docs/qa-2026-12-17.md).

## OpenRouter manifest migration, 2 November 2026

Fourteen additional app/platform key sources received stable encrypted manifests using AES-256-GCM and PBKDF2. Clients need a compatible loader before they can use those files. Pushing a manifest does not install client code.

<!-- PORTFOLIO-METADATA:START -->
## Repository metadata

Current source version: **0.0.4** (2026-12-17).

[Version](VERSION) · [Architecture](architecture.md) · [AI provenance](ai_model.md) · [History](HISTORY.md) · [Changelog](CHANGELOG.md) · [Contributors](CONTRIBUTORS.md) · [Manifest](rahul_manifest.yaml).
<!-- PORTFOLIO-METADATA:END -->
