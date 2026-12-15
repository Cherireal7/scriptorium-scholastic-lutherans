# Volume II source identification

Verified 2026-12-15 against official MDZ catalogue metadata and page images. This report identifies the source and its structure; it is not a translation or a completed scan-completeness audit.

## Edition and witnesses

**Andreas Musculus (1514–1581), Loci communes theologici, tomus secundus**, containing the loci *ad doctrinam operum pertinentes*. Erfurt (*Erphordiae*), Georg Baumann, 1563. The parent acquisition process visually confirmed the title and imprint on Google Books PP1/PP3; those are duplicate title captures.

- Primary Munich witness: [MDZ bsb10330036](https://www.digitale-sammlungen.de/en/view/bsb10330036), Bayerische Staatsbibliothek, shelfmark **2 Hom. 364-1/2**. [Official metadata](https://www.digitale-sammlungen.de/api/metadata/bsb10330036); [IIIF manifest](https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb10330036/manifest).
- This is the witness represented by [Google Books NNBBAAAAcAAJ](https://books.google.com/books?id=NNBBAAAAcAAJ): both records identify Andreas Musculus, Volume II, 1563, Bavarian State Library provenance, and **OCLC 633660014**. The MDZ manifest and the Google inventory both have **462 scan entries**.
- Bibliographic identifiers: **VD16 M 7181**, **BV035414866**, **OCLC 633660014**. [VD16 record link](https://gateway-bayern.de/VD16+M+7181); [BSB catalogue link](https://opacplus.bsb-muenchen.de/title/BV035414866).
- Stable identifier: [urn:nbn:de:bvb:12-bsb10330036-6](https://mdz-nbn-resolving.de/urn:nbn:de:bvb:12-bsb10330036-6).
- Official [PDF download entry point](https://download.digitale-sammlungen.de/BOOKS/download.pl?id=bsb10330036), linked by MDZ. The endpoint was discovered in the library metadata; this report does not assert that a complete PDF was downloaded.
- Alternate physical witness: [MDZ bsb11059676](https://www.digitale-sammlungen.de/en/view/bsb11059676), **Regensburg, Staatliche Bibliothek**, shelfmark **999/2Theol.syst.115(1/2**, Erphordiae: Baumann, 1563. [Official metadata](https://www.digitale-sammlungen.de/api/metadata/bsb11059676); [IIIF manifest](https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb11059676/manifest); [PDF entry point](https://download.digitale-sammlungen.de/BOOKS/download.pl?id=bsb11059676). Its manifest contains **464 images**. The metadata gives BV012798498 and OCLC 633660014.

This is Andreas Musculus's work, not Wolfgang Musculus's *Loci communes theologiae sacrae*. It is the 1563 Baumann edition, not the later 1568, 1573, or 1590 editions.

## Extent and scan-label cautions

The primary Munich catalogue explicitly gives **[4], 210, [13] Bl.**: four preliminary leaves, 210 numbered leaves, and thirteen final unnumbered leaves. This bibliographic extent totals **227 leaves, or 454 page faces**. That arithmetic describes the catalogue collation, not a count of distinct usable images or pages containing translatable text.

The digital object has **462 scan entries**. The subsequent [complete physical audit](physical-sequence.md) reconciles these as 454 catalogued book faces, six repeated captures, and two additional terminal blank captures. It records 451 distinct text-bearing surfaces, three blank faces within the catalogued extent, and no missing text-bearing source surface. In particular, true folios 50v and 182v are present at PA50-IA3 and PA182-IA3; the intervening captures repeat earlier faces. Consult the audit and its per-ID JSON mapping rather than treating the scan count as a leaf count.

Direct page-image checks establish:

- [Scan 433](https://www.digitale-sammlungen.de/en/view/bsb10330036?page=433) bears printed folio **210**, heading *Purgatorium*, and ends the main text with **FINIS**.
- [Scan 435](https://www.digitale-sammlungen.de/en/view/bsb10330036?page=435) starts the unnumbered *Index locorum seu titulorum secundi tomi, eorundemque quaestionum*.
- [Scan 437](https://www.digitale-sammlungen.de/en/view/bsb10330036?page=437) is another unnumbered index page, containing loci XIII–XVIII.
- The MDZ manifest labels scans 435 and 437 as “211” and “212”; those are **viewer labels, not printed folio numbers**. Google has corresponding PA211/PA212 labels. These must not be treated as additional numbered text leaves.
- [Scan 440](https://www.digitale-sammlungen.de/en/view/bsb10330036?page=440) concludes the chapter/question index and begins the alphabetical *Index rerum et vocabulorum memorabilium secundi tomi*. Its instruction explains **a** as the first face of a leaf and **b** as the other; an unqualified folio reference can signify both faces.

The Regensburg catalogue's shorter extent, **[4], 210 Bl.**, omits the final unnumbered material from its extent field even though its digital object continues beyond folio 210. It should not override the fuller Munich collation.

## Chapter starts from the original index

The following headings and folio starts were read directly from Munich scans **435–440**. Latin capitalization and u/v have been normalized; line-break hyphenation has been joined. These are the index's own folio references, not independently verified recto/verso chapter boundaries. The questions beneath each heading are not transcribed here.

| Locus | Latin index heading | Folio start | Index scan |
|---|---|---:|---:|
| I | De bonis operibus | 1 | 435 |
| II | De invocatione | 18 | 435 |
| III | De spe et confidentia in Deum, perseverantia in fide, constantia, &c. | 34 | 435 |
| IV | De gratiarum actione, laude nominis divini, gratitudine erga Deum | 36 | 435 |
| V | De idolatria, magia, astrologia | 39 | 435 |
| VI | De sanctorum invocatione | 44 | 436 |
| VII | Haereses | 48 | 436 |
| VIII | Caeremoniae, traditiones | 56 | 436 |
| IX | Magistratus | 63 | 436 |
| X | Castitas, virginitas | 67 | 436 |
| XI | Matrimonium | 69 | 436 |
| XII | Mortificatio carnis | 77 | 436 |
| XIII | Ieiunium | 80 | 437 |
| XIV | Adulterium, fornicatio, luxus, libido | 84 | 437 |
| XV | Crapula, ebrietas | 87 | 437 |
| XVI | Charitas, mansuetudo, patientia, clementia | 92 | 437 |
| XVII | Correptio fraterna | 98 | 437 |
| XVIII | Lites, contentiones, odium, ira, invidia | 102 | 437 |
| XIX | Eleemosynae | 107 | 438 |
| XX | Divitiae, avaritia | 114 | 438 |
| XXI | Mendacium, calumnia, obtrectatio | 136 | 438 |
| XXII | Superbia | 141 | 438 |
| XXIII | Tentatio, persecutio, crux & afflictio sanctorum, patientia | 146 | 438 |
| XXIV | Mors | 167 | 439 |
| XXV | Resurrectio mortuorum | 174 | 439 |
| XXVI | Iudicium extremum | 187 | 439 |
| XXVII | Vita aeterna, et in hac donorum Dei coronatio in sanctis | 195 | 439 |
| XXVIII | Diabolus | 199 | 440 |
| XXIX | Infernus, purgatorium | 207 | 440 |

Primary index-image URL pattern (replace the scan number): `https://api.digitale-sammlungen.de/iiif/image/v3/bsb10330036_00435/full/1400,/0/default.jpg`.

## Supplemental corroboration

The Bibliographical Society's [Geste library catalogue](https://bibsoc.org.uk/wp-content/uploads/2016/11/GesteCatalogue.pdf#page=223), entry M87, independently describes the 1563 Erfurt Baumann work and gives Volume II as 210 leaves plus index (Adams M2004 for Tomus II). The official MDZ record and the original printed index above remain the controlling sources for this project.
