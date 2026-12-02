# Changelog

All notable changes to the DAM Policy Explorer are recorded here. Versions follow [Semantic Versioning](https://semver.org/).
Known issues and bugs are tracked publicly in [GitHub issues](https://github.com/cyberdudeuk/dam-policy-explorer/issues) and in [docs/defect-register.md](docs/defect-register.md).

## [Unreleased]

### Added

- 1.8.0 (2 December 2026): terms of use page (`terms.html`), used as the terms link in the Microsoft 365 app package; package checks against Microsoft's published Teams and Copilot agent schemas, plus Teams store rules (`tests/check_teams.py`, D-37).

### Changed

- Microsoft 365 app package 1.3.0: the unused `identity` permission is removed and the terms link points to `terms.html`.

### Added (earlier)

- This changelog, and the gds-dtx readiness report in `docs/conformance/`, ahead of the move to gds-dtx.

## 1.1.0

The version in `package.json` when this changelog was started (27 November 2026). Earlier changes are in the [commit history](https://github.com/cyberdudeuk/dam-policy-explorer/commits/main); they were not recorded here at the time.
