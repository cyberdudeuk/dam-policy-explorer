# Changelog

All notable changes to the DAM Policy Explorer are recorded here. Versions follow [Semantic Versioning](https://semver.org/).
Known issues and bugs are tracked publicly in [GitHub issues](https://github.com/cyberdudeuk/dam-policy-explorer/issues) and in [docs/defect-register.md](docs/defect-register.md).

## [Unreleased]

### Changed (1.11.0, 3 December 2026)

- The data quality dimensions vocabulary has a new canonical namespace at the Explorer's home in the Data Asset Management Hub: https://gds-dtx.github.io/data-asset-management-hub/dam-policy-explorer/vocab/dq# (owner decision, 3 December 2026). Every term is declared `owl:sameAs` the identifier of the same name under the first namespace (https://cyberdudeuk.github.io/dam-policy-explorer/vocab/dq#, published from 22 November 2026), and the old address keeps serving the same files, so identifiers already harvested still resolve and lead to the new ones. Plans exported by the data quality action plan tool now use the Hub namespace. A new check stops terms being described under the old namespace or losing their link to it (D-41).

### Changed (3 December 2026, after the Hub release 2026-12-03.1)

- This repository's own site now forwards every page to the same page in the Data Asset Management Hub, keeping any #section. The vocabulary files stay at their address, and installed copies of the app clear their offline store (D-40). The full Explorer is still built and checked here on every change; the Hub installs it from a pinned commit.

### Changed (1.10.0, 3 December 2026)

- The Explorer now lives in the Data Asset Management Hub, at https://gds-dtx.github.io/data-asset-management-hub/dam-policy-explorer/ (owner decision, 3 December 2026). The Hub installs it from a pinned commit of this repository. Its SharePoint portal pages, Power App, issue form and canonical links point there (D-39). The vocabulary namespace is unchanged: identifiers never change.

### Changed (1.9.0, 3 December 2026)

- Every link to the DAM capability playbooks now goes to their home in the Data Asset Management Hub (78 links, including the search results and the Copilot agent's sources); the search snapshot was refreshed from the Hub (46 items, playbooks 1.16.0). A new check stops the retired address coming back (D-38).
- Sources last checked: 3 December 2026. The GOV.UK content API shows none of the eight GOV.UK pages the Explorer cites has changed since 27 May 2026.
- Microsoft 365 app package 1.3.1 (the agent's playbooks source moved to the Hub).

### Added

- 1.8.0 (2 December 2026): terms of use page (`terms.html`), used as the terms link in the Microsoft 365 app package; package checks against Microsoft's published Teams and Copilot agent schemas, plus Teams store rules (`tests/check_teams.py`, D-37).

### Changed

- Microsoft 365 app package 1.3.0: the unused `identity` permission is removed and the terms link points to `terms.html`.

### Added (earlier)

- This changelog, and the gds-dtx readiness report in `docs/conformance/`, ahead of the move to gds-dtx.

## 1.1.0

The version in `package.json` when this changelog was started (27 November 2026). Earlier changes are in the [commit history](https://github.com/cyberdudeuk/dam-policy-explorer/commits/main); they were not recorded here at the time.
