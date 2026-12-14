# Translator source review — Testimonies of Ancient Writers concerning the Lord’s Supper

## Scope and status

The translator’s complete draft and separate full source-image rereading are complete. This report does not replace the independent reviewer’s collation, which remains a separate stage. No final PDF, DOCX, or EPUB formatting audit has been performed by this translator.

Source: *Corpus Reformatorum* XXIII, original Wittenberg 1530 work, authorial text columns 733–752, PDF images 442–451. Bibliographical introduction columns 727–732, images 439–441, is summarized in the Translator’s Introduction. The dedication to Friedrich Myconius is omitted in this CR printing, which points to CR II, pages 29–32; it is not silently supplied. Later editorial appendices described for 1561 and subsequent editions are not incorporated. Joachim Westphal’s distinct compilation is not incorporated.

Reviewed staging file: `work/translation.md`.

SHA-256 at translator freeze: `078ea39c5510bef5275a09e8d292da77438f5a39ae746ee5aec074012b27aaa8`.

Counts at freeze: 9,114 whitespace-delimited words including introduction and notes; 8,240 in the authorial-text section including headings and source markers. All 20 column markers, 733–752, occur exactly once and in order. Nine notes are each called once and defined once. No TODO, TBD, or FIXME placeholders remain.

## Actual source coverage

All thirteen assigned original page images were read before drafting. After the full draft was saved, a separate complete rereading compared every body paragraph and the introduction’s bibliographical claims with the original images. The first reading and the second reading both cover:

| PDF image | Printed columns | Coverage |
| --- | --- | --- |
| 439 | 727–728 | Origin, correspondence with Oecolampadius, original publication |
| 440 | 729–730 | Editions, later appended extracts, German translation |
| 441 | 731–732 | German reprints, Westphal, Oecolampadius’s reply, later authenticity reservations, source omission of dedication |
| 442 | 733–734 | Cyril on John XV and opening of John VI extract |
| 443 | 735–736 | Cyril’s argument from divine power and the continuation on eating Christ’s flesh |
| 444 | 737–738 | Cyril’s conclusion; Chrysostom on John and Matthew |
| 445 | 739–740 | Chrysostom’s continuation and Greek; Vulgarius’s Greek and Mark extract; Hilary begins |
| 446 | 741–742 | Hilary continues; Cyprian and authorship reservation; Irenaeus |
| 447 | 743–744 | Irenaeus’s second passage; Ambrose discussion and lengthy quotation; Gratian’s Augustine composite begins |
| 448 | 745–746 | Composite conclusion, analysis of its sources and sacramental use, Augustine’s tractate begins |
| 449 | 747–748 | Contextual interpretation of Augustine, variant reading, Christological argument |
| 450 | 749–750 | Scripture and metaphor, temptation, conscience, reason, circumcision analogy |
| 451 | 751–752 | Sacramental presence and use; complete closing paragraph and FINIS |

Body sequence, attribution headings, source qualifications, repeated arguments, and the full closing discussion have been retained. This is a translation of the whole printed work, not an anthology of selected passages or a summary.

## Corrections from the second reading

- Column 738: corrected *flagellis interim caedi* to “meanwhile to be scourged”; the first draft had wrongly added a separate slaying. Corrected *trucidarunt* to past “slew,” and restored “ever” in the question about a shepherd feeding his sheep.
- Column 738: the scan unmistakably prints *sordida suscipis omnia*. The intelligible contextual rendering “receivest him with a filthy soul” assumes *anima* for *omnia*. This conjecture is now expressly disclosed in note SV-chrysostom-reading. No claim is made that the reading has been established from the 1530 edition or another textual witness.
- Column 739: reviewed the Greek in enlarged original-PDF crops. Preserved the apparently printed *τοῦτί*, instead of silently replacing it with the more expected *τοῦτ’* or *τοῦτό*. Note SV-vulgarius makes the printed form explicit. Changed the Chrysostom form to *αὐτὸν* according to the visible smooth breathing. These two Greek readings were specifically referred to the independent reviewer for adjudication.
- Column 745: corrected a singular address to plural “ye” in agreement with *putatis*.
- Column 748: corrected *neminem decrevi laedere* to “I have purposed to hurt no one.” The first draft had misread the construction.
- Column 750: corrected *in tali certamine* to “in such a conflict,” not “in this certainty.”
- Restricted the Isaiah note to what this edition actually establishes; removed an unnecessary claim about the textual history behind its wording. Restricted the Vulgarius note to the source heading and its printed Greek instead of implying a separately established identification.

## Independent-review corrections received before freeze

The separate reviewer began source checks while this report was being finalized and identified five additional issues. These were corrected before the frozen file hash above was established. The reviewer has confirmed completion of all thirteen source images and reports no further required textual correction:

- Column 740: *sed in illum convertitur corpus Christi* was previously translated with an unmarked contextual repair. The translation now follows the apparent inversion literally and note SV-vulgarius-reading quotes the print, explaining the grammatical difficulty and a possible *illum* → *illud* correction without substituting it in the text.
- Column 742, Cyprian: removed unsupported “and blood”; translated *cuius corpus sacramenta sunt* as “of which the sacraments are the body.”
- Column 742, Irenaeus: removed the unsupported expanded wording about cup/blood and bread/body. The supplied scan directly calls the cup Christ’s body. The revised English follows this printed clause and notes the oddity; it does not fill the apparent gap from a different text of Irenaeus.

- Column 742, Irenaeus: restored the explicit object *nos* in “redeemed us by his blood,” avoiding an English relative clause that had wrongly made human substance the object of redemption.
- Column 746: corrected *pridem* from the over-specific “the day before yesterday” to “previously”; also restored the explicit *hodierna*, “today’s.”

The independent reviewer also confirmed the Greek readings *αὐτὸν* and *τοῦτί* in the enlarged source images. The reviewer’s full report remains a separate artifact.

## Greek, Scripture, and terminology

The three Greek passages were visually checked: Chrysostom at 739, Vulgarius at 739, and *τὴν ἐπιοῦσαν ἡμέραν* at 743. The first two retain the accompanying Latin explanation as English; the third is given its English meaning in context. Enlarged crops are retained locally as inspection aids. The small breathing on *αὐτὸν* and the unusual printed *τοῦτί* were specifically checked and confirmed by the independent reviewer; no normalized critical Greek text has been substituted.

The local `shared/kjv.json` was used. Two specially marked exact KJV fragments were verified (words, with display capitalization/punctuation normalized): “This is my body” (Matthew 26:26; also Mark 14:22, Luke 22:19, 1 Corinthians 11:24) in the authorial discussion, and “If ye will not believe, surely ye shall not be established” (Isaiah 7:9) in the translator’s note. Patristic extracts and their embedded biblical adaptations are not labelled as exact KJV quotations. The differently worded source form of Isaiah 7:9 is retained in Cyril’s extract. The different forms “Who can eat him afterward?” and “Who can hear him?” in the printed Augustine/Gratian discussion are retained rather than harmonized.

Terminology follows the local brief and selected shared glossary entries: holy Spirit in prose; remission, divine essence, person, sacrament, natural participation, and the distinct descriptions of spiritual and ceremonial eating retained. No theology has been harmonized to later confessional formulations.

## Editorial limits

This is a source-faithfulness review of the CR printing. It does not independently authenticate all patristic attributions or establish Augustine’s manuscript readings. Melanchthon’s source-edition page references for Irenaeus remain historical page references, not invented modern locators. Melanchthon’s contrast between *oportet* and *potest* is preserved and explained as his textual judgment. The printed *omnia* at 738 involves an expressly disclosed contextual conjecture in the English. The apparent inversion at 740 is retained literally, with a possible correction discussed only in the note. Both disclosures should remain in the finished edition.

The parent will assemble the master, apply any independent-review corrections, and perform the final output and formatting checks. No git, shared queue, build script, or unrelated work was modified by this translator.
