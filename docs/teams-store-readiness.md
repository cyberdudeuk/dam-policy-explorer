# Microsoft 365 app: Developer Portal and Teams store readiness

Status on 2 December 2026. The app is registered in Teams Developer Portal as **DAM Policy Explorer**
(app ID `62391348-f59f-420b-a834-0e2bcc33d2fc`). The package is built by `tools/package_teams.py` and checked by
`tests/check_teams.py` against Microsoft's own schemas before anything is published.

## What is in Developer Portal now

| Area | State |
|---|---|
| Basic information | Names, descriptions, version 1.3.0, developer "Government Digital Service", website, privacy and terms links |
| Branding | Colour icon 192 x 192 and outline icon 32 x 32 (white on transparent) from `teams/` |
| App features | Personal app with four tabs (Home, Your return, Track, Ask) plus About; Copilot agent "DAM Policy assistant" |
| Domains | `cyberdudeuk.github.io` |
| Permissions, single sign-on | None. The app has no sign-in and asks for no permissions |
| Owners | One owner |
| App validation | Microsoft's validation service returned an error (HTTP 500) on 2 December 2026; the package passes Microsoft's published schemas here instead |

The terms link in Developer Portal still points to `about.html#transparency` until this release is published.
After the release, update the terms link in Developer Portal to `terms.html` (or re-import the zip from `downloads/`).

## Teams store submission checklist

| Checklist item | State | Evidence or next step |
|---|---|---|
| Sign in, sign out and sign up | Not applicable | No sign-in; no permissions requested |
| Testing notes | Ready | See "Notes for reviewers" below |
| Names, descriptions and links consistent | Ready in this repository and Developer Portal | Partner Center does not exist yet |
| Valid domains you control, HTTPS only | HTTPS: yes. Ownership: **no** | Hosted on a personal GitHub Pages domain. Store review expects a domain the publisher controls (for example Azure Static Web Apps under a DSIT or DCMS subscription) |
| Publisher Attestation | Not started | Done in Partner Center after the first store publication |

Other blockers for the Teams store, outside the checklist:

1. **Publisher.** The store needs a Partner Center account and a verified publisher for the organisation named as developer. That is a departmental decision.
2. **Prototype label.** The app says it is a prototype. Store review rejects apps presented as test versions.
3. **Copilot agent review.** Declarative agents get a separate responsible AI review in the store.

Most coordinators work in other departments' tenants. Each tenant's Teams admin has to allow a store app, and can
upload the custom package instead, so the store saves those admins work but does not get round them.

## Notes for reviewers

- **Purpose.** Helps people in UK government departments and arm's length bodies apply the Data Asset Management Policy.
- **Accounts.** None needed. No sign-in, no credentials, no permissions.
- **Features to test.**
  1. Home tab: choose a role and follow its journey (each task is within three choices of Home).
  2. Your return: the twelve steps; progress is saved in the browser only.
  3. Asset test (from Home): answer the four scope questions for a sample asset.
  4. Track: record a stage; check a list with "Is my list ready to send?" (the file is read in the browser and never uploaded).
  5. Ask: type "Do arm's length bodies send their own return?" and open an answer with its source.
  6. Display settings: switch light, dark and high contrast; the Teams theme is followed automatically.
  7. Copilot: open "DAM Policy assistant" and try a conversation starter; answers cite GOV.UK or the explorer.
- **Data.** No cookies, analytics or tracking; nothing is sent to a server. See `about.html#privacy` and `terms.html`.

## Effort to run

Publishing to an organisation: re-import the package after a release that changes the manifest (a few minutes).
Teams store: add a Partner Center account, a yearly Publisher Attestation, re-review on every manifest change, and
keeping Partner Center text in step with the app.
