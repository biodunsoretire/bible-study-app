# Daily Word 365 — Nigerian IP counsel review brief

**Purpose:** request an independent Nigerian intellectual-property review of the proposed software licensing, copyright notices, branding policy and third-party resource distribution. This is a factual issue list, not a legal opinion or a representation that rights have been cleared.

## Decisions proposed by the project owner

- License original Daily Word 365 software under GNU GPL version 3 or (at the licensee's option) any later version.
- Keep personal copyright ownership with Abiodun Soretire only for original material he actually authored, subject to contributors' rights and any employment, contractor, volunteer or assignment arrangements.
- Protect the Daily Word 365 name, logo and official identity separately through trademark/branding rules, without restricting rights that GPL grants in the software.
- Keep every third-party Bible translation, dictionary, commentary, dataset, font, image, icon, audio item, library and other asset under its own applicable licence or permission.
- Do not merge the proposed licensing branches or publish a licensing claim until review and outstanding evidence are complete.

## Questions for counsel

1. **Ownership and authorship:** What evidence is required to support the owner's personal copyright claim? Review contributor, contractor, volunteer, ministry and AI-assisted contributions; identify any assignment, employment or licence issues.
2. **GPL-3.0-or-later scope:** Confirm which source files are eligible for GPL, whether bundled resource packs are separate/independent works, and whether any combined or adapted third-party material is incompatible.
3. **Android distribution:** Review GPLv3 source-code delivery and installation-information obligations for the signed Android APK and any user product; advise how to comply without publishing private signing credentials or security secrets.
4. **CC BY / CC BY-SA resources:** Review attribution, change notices, ShareAlike scope, source availability and whether converted/compressed Bible packs constitute adaptations.
5. **Bible editions:** Verify each exact edition, source archive, rights holder, territory and permission for KJV, BSB, WEY, LXX/LXXEXT, OYCB, IBO, HAU, LSG, OST, HEB, GRK, LAT BLI (Bíblia Livre, Brazilian Portuguese) is identified as CC BY 3.0 Brazil, copyright © 2018 Diego Santos, Mario Sérgio and Marco Teles; preserve source/author attribution and confirm territorial treatment.
6. **Restricted texts:** Confirm the treatment of YOR, which remains removed/blocked pending exact-edition written permission; NLT, AMP and MSG under API.Bible/publisher terms; and the 1915 ISBE data pending proof of exact edition and digital transcription provenance.
7. **Commentaries and dictionaries:** Review John Gill and Matthew Henry based on Free Use Bible API Public Domain Mark metadata and pinned hashes; distinguish those texts from CCEL's separate digital editions. Review Smith's parsed dataset (CC BY 4.0), Webster 1828 (CC BY-SA 4.0) and Strong's text/digitisation provenance.
8. **Other assets and software dependencies:** Review app icons (`icon.svg`, `icon-192.png`, `icon-512.png`), fonts/media if any, npm lockfile, Maven/Gradle runtime and build dependencies, GitHub Actions and licences/notices of bundled libraries.
9. **Branding:** Review separate trademark protection for Daily Word 365 name, logo and official identity, and the proposed rules for modified builds and redistribution.
10. **External services and online data:** Review API.Bible's non-commercial agreement, FUMS reporting and per-translation publisher terms; GoatCounter's ISC client script and hosted analytics terms; dictionaryapi.dev's returned per-entry data licences and cached-reference attribution; and Wikisource/Easton's source-page attribution.
11. **Territory and duration:** Confirm Nigerian copyright term, foreign-work treatment, applicable treaty obligations and any territorial limits in source permissions.
12. **Notices and user information:** Review in-app copyright/licence notices, third-party resource notices, source-code access, modified-version marking, warranty disclaimer and release/download pages.

## Known technical evidence

- PWA licensing PR #114 and Android licensing PR #51 remain draft/open/unmerged.
- PWA licensing branch removes YOR integration and ISBE data/cache, removes the CCEL-derived Matthew Henry Song of Solomon pack, and validates commentary metadata/hashes before rebuild.
- The generated PWA manifest lists 14 Bible pack IDs and John Gill/Matthew Henry; the PWA notice register separately identifies BLI as unresolved.
- Android has a committed npm lockfile and a fresh dependency audit is being run with `npm ci`; Maven/Gradle results must be reviewed after completion.
- Earlier dependency counts are historical evidence only and are not a current clearance certificate.
- Git commit history alone does not prove sole authorship or ownership.

## Requested counsel deliverables

Please provide (a) a written risk assessment, (b) a file/resource-by-resource clearance or hold list, (c) required changes to GPL/branding/attribution notices, (d) contributor assignment or permission documents required, and (e) a clear list of conditions that must be satisfied before either PR can be merged or any new licensing claim can be published.

**No representation of complete legal clearance is made by this brief.**


## API.Bible terms requiring specific review

Review the current 15 December 2026 API.Bible Terms and Conditions, especially sections 4, 5, 7, 9.1, 9.10, 11 and 12. They prohibit altering or redistributing API content without written approval; require direct IP Holder licences for some third-party texts; require translation-specific attribution; require cached content to be refreshed at least every 30 days; require FUMS reporting for every displayed view, including cached content; and impose DRM/copy, territory and device restrictions. The express TTS permission list includes NLT and The Message (only while the app has a current valid translation licence), but does not include AMP. The TTS permission is ephemeral, one chapter at a time, with no recording/storage or external download. Counsel should advise whether DW365's verse parser, IndexedDB cache, copy-range feature and shared TTS controls satisfy or require written waivers under those terms. The project's no-ad/no-subscription/no-paid-feature model matches the published non-commercial agreement but does not resolve these other conditions.
