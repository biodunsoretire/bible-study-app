# Daily Word 365 — Bible Translation Catalogue & Licence Audit

Audit date: 18 December 2026  
Policy: Include only Public Domain, CC0, CC BY, or CC BY-SA Scripture texts that explicitly permit commercial redistribution. Exclude NC licences. Do not use ND texts in converted app data unless the exact redistribution is an unchanged copy and counsel confirms the format conversion is permitted. A download being publicly available is not permission to redistribute.

## Existing app inventory (from `index.html`)

- KJV and KJV Lite
- Bíbélì Mímọ́ (YOR) — **still exposed in the current `main/index.html`** reader selector and offline-download UI; rights are not cleared and the edition must be removed from the distributable app/build until written redistribution permission is verified.
- Biblica Open Yoruba Contemporary Bible (OYCB)
- NLT, AMP, The Message (API.Bible; chapter caching only under current permissions)
- Berean Standard Bible (BSB)

The three API.Bible texts must remain subject to their API.Bible/publisher agreements. Do not turn their chapter caches into bundled full-text downloads without written permission. **YOR is not cleared and remains a release blocker.** The `main` baseline still exposed YOR, but the draft `licensing/gpl-3.0-or-later` branch now removes it from reader and comparison selectors and the offline-resource panel, blocks direct chapter retrieval, and migrates the IndexedDB cache to delete previously cached YOR chapter records. These changes require successful CI, merge approval and deployment verification before the public PWA is considered corrected. Do not ship or redistribute YOR text, caches, or packs unless the exact edition and written permissions are verified. OYCB is a separate translation and must not be confused with YOR.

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
| Ancient Greek Old Testament — Greek Septuagint (Swete base with supplement) | All 39 Old Testament books in the app's existing 66-book navigator; Greek Esdras B is split into Ezra and Nehemiah | 38 Swete books: CC BY-SA 4.0 for digital text/annotations; Ecclesiastes supplement: Public Domain according to eBible.org GRCLXX | Builder packages all 39 app-mapped Old Testament books (927 chapters); Proverbs follows Swete's native 29-chapter Greek arrangement, while the other books retain their source chapter structures. Ecclesiastes is separately supplemented and attributed. | Swete: https://github.com/nathans/lxx-swete — pinned to 26bad3eb42bba98471d154c954e36a6f30a0279d; Ecclesiastes: https://ebible.org/details.php?id=grclxx and https://ebible.org/Scriptures/grclxx_usfm.zip |
| Expanded Greek Septuagint collection — LXXEXT | 17 additional books and Greek textual additions, separate from the 39-book navigator scope: 1 Esdras, Judith, Tobit, 1–4 Maccabees, Odes (including the Prayer of Manasseh), Wisdom of Solomon, Sirach, Psalms of Solomon, Psalm 151, Baruch, Letter of Jeremiah, Susanna, Old Greek Daniel, and Bel and the Dragon | CC BY-SA 4.0 for digital text and annotations | Packaged as a separate 217-chapter collection with its own reader and offline download. The pinned digital transcription omits Odes 4 and Wisdom 15; the reader preserves these chapter-number gaps rather than fabricating or silently renumbering text. It is an expanded Swete collection, not a claim that all Septuagint manuscript traditions have an identical canon. | https://github.com/nathans/lxx-swete — pinned to 26bad3eb42bba98471d154c954e36a6f30a0279d; https://creativecommons.org/licenses/by-sa/4.0/ |
| Hebrew — Franz Delitzsch Modern Hebrew Bible | Complete Bible edition listing | Public Domain | Eligible | https://ebible.org/heb/copyright.htm |
| Latin — Clementine Vulgate 1598 (with Glossa Ordinaria Migne 1880 source edition) | Complete source edition; current app pack limited to its 66-book navigator | Public Domain | Integrated into offline-pack build for the app-supported 66 books; deuterocanonical books are not yet represented in the app | https://ebible.org/details.php?id=latVUC — USFM; source archive https://ebible.org/Scriptures/latVUC_usfm.zip |
| Syriac / Aramaic | No source-level text edition with sufficiently clear redistribution terms confirmed in this audit | Not yet cleared | Do not package until the exact Peshitta/Aramaic edition and digital text licence are verified | CrossWire module-level licences vary; inspect each module's About file and obtain direct permission where necessary |

## Current implementation status\n\nThe offline builder now targets HAU (66 books), HEB (39 Old Testament books), GRK (27 New Testament books), LAT (the 66 books currently supported by the app), WEY (27 New Testament books), and LXX (39 Old Testament books in the app navigator: 37 Swete CC BY-SA 4.0 books plus Public Domain Proverbs and Ecclesiastes supplements from eBible.org GRCLXX). Preserve each source attribution and the Swete ShareAlike obligation. Deuterocanonical books are not yet represented in the app's 66-book navigator. The builder validates each declared book/chapter scope before writing compressed chapter packs. These editions must not be described as a full 66-book coverage for HEB or GRK. Generated packs are committed by the GitHub Actions offline-library workflow.\n\n## Implementation and compliance rules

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


## Translation-method balance target (18 December 2026)

The app's agreed comparison set uses four reader-facing English translation-method families. Nigerian-language editions are catalogued separately and are not counted toward the English method targets. Counts include editions already available in the app; API.Bible access remains subject to its existing publisher/API terms and is not a grant of offline redistribution rights.

| Method family | Existing editions counted | Current count | Target | Status |
|---|---|---:|---:|---|
| Formal / literal and balanced | KJV (formal/traditional); BSB (balanced/optimal equivalence) | 2 | 2 | Met |
| Dynamic / meaning-based | NLT (API.Bible) | 1 | 2 | One more needed |
| Expanded / explanatory | AMP (API.Bible) | 1 | 2 | One more needed |
| Paraphrase | The Message / MSG (API.Bible) | 1 | 2 | One more needed |

**Language editions kept outside the English method comparison:** OYCB is a Nigerian-language translation and is catalogued in the Nigerian-language collection. It must not be counted as an English dynamic-equivalence edition.

AMP is retained as an expanded/explanatory rendering, not mislabelled as a conventional dynamic translation. BSB is retained in the balanced/formal comparison family as previously agreed, while its distinct "optimal equivalence" description is preserved. These labels describe broad reader-facing families, not a claim that every translation fits one exclusive scholarly taxonomy.

### Audited candidates for the outstanding places

| Candidate | Method fit | Coverage | Rights / source finding | Decision |
|---|---|---|---|---|
| Weymouth New Testament in Modern Speech (1903) | Idiomatic, meaning-focused modern-English translation; its preface describes accurate, natural expression of the Greek sense | New Testament | Project Gutenberg supplies plain-text book files with explicit chapter:verse identifiers (for example, 001:001), and identifies the edition as public domain in the United States: https://www.gutenberg.org/ebooks/8828 and https://www.gutenberg.org/ebooks/8849. Gutenberg's terms require preserving its licence/trademark notices unless all Gutenberg references are removed; confirm applicable Nigerian copyright treatment before redistribution. | Best current candidate for the second dynamic/meaning-based slot. The text structure is suitable for automated parsing in principle; still validate the complete 27-book NT corpus, verse coverage, and app rendering before packaging. Label clearly as NT-only. |
| Rotherham's Emphasized Bible (1902) | Literal translation with emphatic typography, symbols, and structural layout; it is **not** an Amplified-style lexical expansion | Complete Bible | The specific CrossWire module identifies the text as Public Domain: https://crosswire.org/sword/modules/ModInfo.jsp?modName=Rotherham | Eligible as a formal/emphasis study edition, but do not count it as a second AMP-style expanded translation without clearly renaming the family. |
| Baxter's Paraphrase of the New Testament (1685) | Explicit paraphrase | New Testament | Digital Bible Society catalogues the 1699 edition as Public Domain with licence marked OPEN and links a full-text PDF scan: https://arc.dbs.org/data/scripture/ENGBAX/index.html. A separate 1685 scan is also available: https://commons.wikimedia.org/wiki/File:A_paraphrase_on_the_New_Testament,..._1685_(IA_bim_early-english-books-1641-1700_a-paraphrase-on-the-new-_baxter-richard_1685_0).pdf | Strong paraphrase candidate with clearer rights metadata than previously recorded, but the linked PDF still needs text extraction, separation of paraphrase from notes, and verse alignment before packaging. |
| Hammond's Paraphrase and Annotations on the New Testament (1675) | Explicit paraphrase with explanatory annotations | New Testament | Public-domain historical scan located; no verified verse-aligned digital text source yet: https://commons.wikimedia.org/wiki/File:A_paraphrase,_and_annotations_upon_all_the_books_of_the_New_Testament._1675_(IA_bim_early-english-books-1641-1700_a-paraphrase-and-annota_hammond-henry_1675).pdf | Additional paraphrase candidate; requires transcription/source validation and careful separation of paraphrase text from annotations. |
| Doddridge's Family Expositor (1739–1756; later reprints) | Explicit paraphrase and version with critical notes and practical applications | New Testament | Digital Bible Society catalogues an 1825 edition as Public Domain / OPEN and identifies it as a six-volume NT paraphrase; a scanned 1825 edition is available: https://arc.dbs.org/data/scripture/ENGFAM/index.html and https://commons.wikimedia.org/wiki/File:English_%281825%29_Family_Expositer_New_Testament_%28Doddridge%29_%28IA_ENGFAM_DBS_HS%29.pdf | Strong alternative to Baxter/Hammond for the second paraphrase slot; still needs text extraction and separation of paraphrase from annotations. |
| The Living Oracles (1826/1835) | Free, explanatory New Testament rendering with editorial emendations; paraphrastic elements | New Testament | Historical editions are public domain, but the CrossWire module's distribution licence is listed as null. CrossWire warns that module availability does not itself grant redistribution rights: https://www.crosswire.org/sword/modules/ModInfo.jsp?modName=LO and https://www.crosswire.org/sword/about/license.jsp | Do not use the CrossWire module as a redistribution source. Seek an independently verified public-domain transcription. |

### Remaining release gates

1. Dynamic/meaning-based: Weymouth is the strongest currently identified candidate; verify and convert the original text with complete NT book/chapter/verse alignment.
2. Expanded/explanatory: no second edition has yet passed exact-edition rights and source review. Further candidates checked: Newcome's Corrected New Testament (1808) is a public-domain corrected revision with critical/explanatory notes, not an inline expanded translation (https://arc.dbs.org/data/scripture/ENGNCN/index.html); Ferrar Fenton (1903) is a complete public-domain translation with critical notes, not a synonym-expansion method (https://arc.dbs.org/data/scripture/ENGFFB/index.html); Worrell (1904) is a formal NT revision with doctrinal notes, not an expanded rendering (https://arc.dbs.org/data/scripture/ENGWORR/index.html). These are not counted as AMP-style expanded equivalents. Kenneth Wuest's Expanded Translation is a genuine expanded NT rendering, but its publisher copyright notices (1956–1961 and renewal) make it unavailable for bundling without permission: https://biblia.com/api/plugins/embeddedpreview?resourceName=LLS%3A1.0.111. The Expanded Bible (2011) is also copyrighted and its publisher quotation permission expressly excludes complete books: https://www.biblegateway.com/versions/Expanded-Bible-EXB/. Rotherham is emphatic-literal, not AMP-style expansion. Do not misclassify it to make the count reach two.
3. Paraphrase: Baxter has a Digital Bible Society catalogue record marked Public Domain / OPEN, but its linked text is a PDF scan. Hammond likewise has a public-domain historical scan. Both still require reliable transcription, separation of paraphrase from annotations, and verse alignment.
4. Do not claim the four-family two-edition target is complete until each candidate has passed exact-edition rights review, source-text provenance review, verse/book coverage checks, and app-reader validation. An edition may be New-Testament-only if the catalogue and download manager explicitly say so. Never convert a CrossWire module with a null or restricted module licence merely because the module can be downloaded.
