# Papers still needed for Gate 1 (raw heart inhibitor titrations)

DOIs below were checked against Crossref on 2026-11-16 (title, journal, volume and pages match). Unverified ones are marked.
Drop PDFs in `~/Downloads/mito-papers/`. Never pass a CAPTCHA, paywall or bot check to get them; log blocks in `BLOCKED.md`.

## What to check in every paper (admission rules, `TITRATION_PROTOCOL.md`)
1. Isolated mammalian mitochondria (not homogenate, skinned fibres or cells), state 3, substrate and temperature stated.
2. **RCR >= 10** reported in the text or a table for the prep used. No RCR = not admitted.
3. Raw respiration-vs-inhibitor-dose points in a figure or table (not only derived FCCs or thresholds).
4. Species and tissue (rat heart preferred; record whatever it is).
5. Not a curve any model in the comparison was fitted to.
Record page, figure and the RCR sentence in `TITRATION_DATA.md` and commit before any scoring.

| # | Citation | DOI | Why we need it |
|---|---|---|---|
| 1 | Doussière J, Ligeti E, Brandolin G, Vignais PV (1984). Control of oxidative phosphorylation in rat heart mitochondria. The role of the adenine nucleotide carrier. *Biochim Biophys Acta* 766:492–500. | 10.1016/0005-2728(84)90265-2 (verified; Crossref spells the second author "Lighti") | Rat heart, CAT titration of the ANT. RCR unknown. |
| 2 | Moreno-Sánchez R, Devars S, López-Gómez F, Uribe A, Corona N (1991). Distribution of control of oxidative phosphorylation in mitochondria oxidizing NAD-linked substrates. *Biochim Biophys Acta* 1060:284–292. | 10.1016/S0005-2728(05)80318-4 (verified) | Inhibitor titrations with NAD-linked substrates; Rossignol 2000 cites its heart values. Tissue and RCR to check. |
| 3 | Gellerich FN, Bohnensack R, Kunz W (1983). Control of mitochondrial respiration. The contribution of the adenine nucleotide translocator depends on the ATP- and ADP-consuming enzymes. *Biochim Biophys Acta* 722:381–391. | 10.1016/0005-2728(83)90086-5 (verified) | CAT titrations of respiration. Tissue (liver or heart) and RCR to check. |
| 4 | Gellerich FN, Kunz WS, Bohnensack R (1990). Estimation of flux control coefficients from inhibitor titrations by non-linear regression. *FEBS Lett* 274:167–170. | 10.1016/0014-5793(90)81355-R (verified; Crossref lists no authors, authors from the project's earlier notes) | Method paper whose fitted titration curves may be tabulated or plotted. Tissue and RCR to check. |
| 5 | Groen AK, Wanders RJA, Westerhoff HV, van der Meer R, Tager JM (1982). Quantification of the contribution of various steps to the control of mitochondrial respiration. *J Biol Chem* 257:2754–2757. | 10.1016/S0021-9258(19)81026-8 (verified) | Classic inhibitor-titration FCC paper. Probably rat **liver**: admissible only if the rules allow non-heart tissue, so lower priority. |
| 6 | Raw isolated-heart inhibitor titrations from the Beard lab (unpublished data, requested by email 2026-11-13). | n/a | Their preps report RCR >= 10; the most likely admissible source. |

Already read and rejected: Rossignol 1999 (JBC 274:33426) and Rossignol 2000 (Biochem J 347:45), heart RCR 5.1 ± 1.2; Tepp 2011 (RCR >= 6, reference-only). See `TITRATION_DATA.md`.
