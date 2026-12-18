# Daily Word 365 — Bible Translation Catalogue & Licence Audit

Audit date: 18 December 2026  
Policy: Include only Public Domain, CC0, CC BY, or CC BY-SA Scripture texts that explicitly permit commercial redistribution. Exclude NC licences. Do not use ND texts in converted app data unless the exact redistribution is an unchanged copy and counsel confirms the format conversion is permitted. A download being publicly available is not permission to redistribute.

## Existing app inventory (from `index.html`)

- KJV and KJV Lite
- Bíbélì Mímọ́ (YOR)
- Biblica Open Yoruba Contemporary Bible (OYCB)
- NLT, AMP, The Message (API.Bible; chapter caching only under current permissions)
- Berean Standard Bible (BSB)

The three API.Bible texts must remain subject to their API.Bible/publisher agreements. Do not turn their chapter caches into bundled full-text downloads without written permission. Confirm the rights and source of the existing YOR Bíbélì Mímọ́ edition separately; do not infer its licence from OYCB.

## Nigerian languages

| Language / edition | Coverage indicated by source | Licence | Decision | Source / formats |
|---|---|---|---|---|
| Yoruba — Open Yoruba Contemporary Bible (OYCB) | Complete Bible | CC BY-SA 4.0; Biblica trademark and attribution notice required | Already present; keep source notices and preserve trademark when distributing unchanged text | https://ebible.org/details.php?id=yor — USFM, USFX, Browser Bible, HTML, ePub |
| Igbo — Biblica Open Igbo Contemporary Bible | Complete Bible listing | CC BY-SA 4.0; Biblica trademark notice required | Eligible | https://ebible.org/details.php?id=ibo — USFM, USFX, Browser Bible |
| Hausa — Biblica Open Hausa Contemporary Bible (2020) | Complete 66-book Bible | CC BY-SA 4.0; Biblica trademark and attribution notice required | Integrated into offline-pack build; preserve notice and identify conversion changes | https://ebible.org/details.php?id=hausa — USFM, USFX, HTML, ePub; source archive https://ebible.org/Scriptures/hausa_usfm.zip |
| Hausa — Litafi Mai-tsarki | New Testament | CC BY-SA 4.0 | Eligible as NT-only; label coverage clearly | https://ebible.org/details.php?id=hauulb |
| Tarok Bible | Published as a Bible, but available book list is a selection rather than the complete 66-book canon | CC BY-SA 4.0 | Eligible as a partial translation; verify book list against downloaded USFM before packaging | https://ebible.org/details.php?id=yer — USFM, USFX, HTML, ePub, SWORD |
| Etulo NT | New Testament | CC BY-SA 4.0 | Eligible as NT-only | https://ebible.org/details.php?id=utr — USFM, USFX, Browser Bible |
| Amo NT | New Testament | CC BY-SA 4.0 | Eligible as NT-only | https://ebible.org/details.php?id=amo — USFM, USFX, Browser Bible |
| Ga'anda | Scripture portions (catalogue title says NT+) | CC BY-SA 4.0 | Eligible as portions; confirm exact book coverage | https://ebible.org/gqa/copyright.htm |
| Bu (Bauchi State) NT | New Testament | CC BY-SA 4.0 | Eligible as NT-only | https://ebible.org/details.php?id=zbu |

Do not include Nigerian Pidgin or Ikwo editions that are marked All Rights Reserved without separate written permission. Do not include Boko as currently licensed: its notice is CC BY-NC-ND, which fails the commercial redistribution rule.

The eBible Nigeria catalogue is a discovery list, not a blanket licence. Every edition must retain its own copyright statement.

## French

| Edition | Coverage | Licence | Decision | Source / formats |
|---|---|---|---|---|
| Louis Segond 1910 | Complete Bible | Public Domain | Eligible; strong first French candidate | https://ebible.org/details.php?id=fraLSG — USFM, USFX, HTML, ePub, SWORD |
| Ostervald (La Sainte Bible) | Complete Bible | Public Domain | Eligible | https://ebible.org/details.php?id=fra_fob — USFM, USFX, HTML, ePub, SWORD |
| Bible J.N. Darby | Complete Bible | Public Domain (source identifies the 2024 revision) | Eligible; validate edition/source files before packaging | https://ebible.org/details.php?id=frajnd — USFM, USFX, HTML, ePub, SWORD |
| Sainte Bible néo-Crampon Libre | Bible edition | CC BY-SA 4.0 | Eligible with attribution and ShareAlike compliance | https://ebible.org/francl/copyright.htm |

## Spanish

| Edition | Coverage | Licence | Decision | Source / formats |
|---|---|---|---|---|
| Reina-Valera 1909 | Complete Bible | Public Domain | Eligible | https://ebible.org/Scriptures/copyright.php (ID spaRV1909) |
| Santa Biblia libre para el mundo | Complete-canon draft | Public Domain | Eligible; mark as draft/revision in progress | https://ebible.org/details.php?id=spablm — USFM, USFX, HTML, ePub, SWORD |
| Santa Biblia libre Latinoamericano | Complete-canon draft | Public Domain | Eligible; mark as draft/revision in progress | https://ebible.org/details.php?id=spabll — USFM, USFX, HTML, ePub, SWORD |
| Versión Biblia Libre | New Testament edition | CC BY-SA 4.0 | Eligible as NT-only | https://ebible.org/details.php?id=spavbl |
| Palabra de Dios para ti | Bible edition | CC BY 4.0 | Eligible with attribution and change notice | https://ebible.org/spapddpt/copyright.htm |

## Portuguese

| Edition | Coverage | Licence | Decision | Source / formats |
|---|---|---|---|---|
| Bíblia Livre (Brazilian Portuguese) | Bible edition | CC BY 3.0 Brazil | Eligible with author/source attribution | https://ebible.org/details.php?id=porbr2018 — USFM, USFX, HTML, ePub, SWORD |
| A Bíblia Sagrada, Tradução para Tradutores | Bible edition | CC BY-SA 4.0 | Eligible with attribution and ShareAlike compliance | https://ebible.org/details.php?id=portft — USFM/USFX and other formats |

## Original biblical languages

| Language / edition | Coverage | Licence | Decision | Source |
|---|---|---|---|---|
| Ancient Greek — Tischendorf 8th edition | New Testament | Public Domain | Eligible | https://ebible.org/details.php?id=grc-tisch |
| Ancient Greek — SBL Greek New Testament | New Testament (27 books) | CC BY 4.0 | Integrated into offline-pack build; retain copyright/source notice and indicate conversion changes | https://ebible.org/details.php?id=grcsbl — USFM; source archive https://ebible.org/Scriptures/grcsbl_usfm.zip |
| Hebrew — Westminster Leningrad Codex (eBible edition) | Old Testament (39 books) | Public Domain | Integrated into offline-pack build; use the eBible public-domain edition, not the separate Groves Center NC-ND morphology/syntax datasets | https://ebible.org/details.php?id=hebwlc — USFM; source archive https://ebible.org/Scriptures/hebwlc_usfm.zip |
| Hebrew — Franz Delitzsch Modern Hebrew Bible | Complete Bible edition listing | Public Domain | Eligible | https://ebible.org/heb/copyright.htm |
| Latin — Clementine Vulgate 1598 (with Glossa Ordinaria Migne 1880 source edition) | Complete source edition; current app pack limited to its 66-book navigator | Public Domain | Integrated into offline-pack build for the app-supported 66 books; deuterocanonical books are not yet represented in the app | https://ebible.org/details.php?id=latVUC — USFM; source archive https://ebible.org/Scriptures/latVUC_usfm.zip |
| Syriac / Aramaic | No source-level text edition with sufficiently clear redistribution terms confirmed in this audit | Not yet cleared | Do not package until the exact Peshitta/Aramaic edition and digital text licence are verified | CrossWire module-level licences vary; inspect each module's About file and obtain direct permission where necessary |

## Current implementation status\n\nThe offline builder now targets four additional editions: HAU (66 books), HEB (39 Old Testament books), GRK (27 New Testament books), and LAT (the 66 books currently supported by the app). The builder validates each declared book/chapter scope before writing compressed chapter packs. These editions must not be described as a full 66-book coverage for HEB or GRK. Generated packs are committed by the GitHub Actions offline-library workflow.\n\n## Implementation and compliance rules

1. Store each Scripture text as a separately identifiable resource with its own source URL, copyright notice, licence identifier, language, dialect, canon/book coverage, edition date, and checksum.
2. Include an in-app copyright/licence page and a bundled text-resource notice for every edition. Preserve Biblica notices and trademarks exactly where required.
3. Keep CC BY and CC BY-SA texts in separately identifiable data packs. For adaptations of CC BY-SA texts, publish the adapted text pack under the same licence and identify changes. Do not imply that the entire Daily Word 365 application is licensed under CC BY-SA.
4. Do not include images, maps, artwork, audio, or fonts from eBible pages unless their separate rights are cleared; Scripture-text permission does not automatically license accompanying media.
5. Before release, validate each downloaded USFM/USFX pack: all books/chapters expected for its declared coverage, verse counts, verse numbering, encoding/diacritics, headings, footnotes, and text checksums.
6. Do not use CrossWire as a blanket permission source. CrossWire states that individual text modules have differing copyrights and some are not distributable outside its own distribution arrangements.
7. Existing NLT, AMP, MSG and BSB permissions are not reclassified by this audit. Their current app access and any future full offline redistribution must continue to follow the respective publisher/API agreement.

## Sources and licence policy

- eBible says each translation has its own copyright/permissions statement and directs app publishers to check that statement individually: https://www.ebible.org/faq.php
- eBible's legal policy distinguishes Public Domain texts from individually licensed copyrighted texts: https://ebible.org/legal.php
- CrossWire says text-module add-ins have differing copyrights: https://www.crosswire.org/sword/about/license.jsp
- CrossWire FAQ warns that some modules are licensed to CrossWire for distribution only: https://crosswire.org/faq/

This is a research and engineering clearance register, not a legal opinion. Re-check source notices and files at the time of each release.
