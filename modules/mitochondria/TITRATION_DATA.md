# Titration data hunt (2026-11-11/12). Nothing scored; `verifier/data/titration.yaml` not touched.

Admission rules are those in `TITRATION_PROTOCOL.md`: isolated mammalian heart mitochondria, state 3, substrate and temperature stated, **RCR >= 10 reported in the source**, raw respiration-versus-inhibitor points available (tabulated or digitisable), not fit to by any model in the comparison.

## 2026-11-13 update: Rossignol 1999 and 2000 read from PDF. Both rejected (heart RCR 5.1 +/- 1.2 < 10). Still no curve admitted.

## Result: no curve admitted. Admitted per inhibitor: rotenone 0, antimycin 0, cyanide 0, CAT 0, oligomycin 0.

## Method (what was actually searched)
- Europe PMC REST, 10 queries (rat/cardiac mitochondria plus titration, flux control coefficient, threshold, CAT/atractyloside, oligomycin, RCR, Saks, Gellerich; open access only). 359 open-access candidates, 288 had a full text readable by script.
- Each full text was counted for heart, rat, the five inhibitors, titration terms and any RCR sentence with a value from 6 to 40; the 159 that mention heart, rat, mitochondria and at least one inhibitor were screened by those counts, and the best ten were read in context.
- Zenodo (3 queries) and Dryad (1 query): no dataset of inhibitor titrations in isolated heart mitochondria.
- Chrome extension for pages scripts cannot fetch. PMC PDF and the JBC full text both returned a CAPTCHA or bot check; I did not attempt to pass it.
- Screening by keyword counts can miss a paper that words these things unusually. The could-not-read list below is where a miss is most likely.

## Admitted
None.

## Rejected (read or checked)
| Source | OA / licence | What it is | Why rejected |
|---|---|---|---|
| Rossignol et al. 1999, J Biol Chem 274:33426 | read from PDF 2026-11-13 | Threshold curves (respiration vs % step inhibition) for 7 steps, rat mitochondria from five tissues, pyruvate 10 mM + malate 10 mM, ADP 2 mM | **RCR fails.** Table I (p. 33430): heart RCR **5.1 +/- 1.2** (n = 11), state 3 189 +/- 41 natom O/min/mg; muscle 4.5, liver 3.2, kidney 4.4, brain 2.6. Text: preps used 'only when the respiratory control ratio was close to values reported in the literature'. Also, Figs 2-3 plot respiration against % inhibition of the isolated step (derived axis), not against inhibitor dose. |
| Rossignol et al. 2000, Biochem J 347:45 (PMC1220929) | read from PDF 2026-11-13 | Respiration and isolated-step activity vs inhibitor concentration (Figs 1-6: rotenone, antimycin, KCN, oligomycin, CAT, mersalyl), rat heart among five tissues, same preps and buffer as 1999 | **RCR fails.** Materials and methods (p. 46): 'for heart, 5.1 +/- 1.2' (mean +/- S.E.M., at least nine isolations). Raw dose curves exist (Figs 1-6) but the prep is below the RCR >= 10 cutoff. Reference-only, like Tepp. |
| Bazil et al. 2016, Biophys J (PMC4776027), "Catalytic coupling of OxPhos, ATP demand and ROS" | PMC, not an open licence | Model calibrated to isolated rat heart mitochondria at different workloads | Abstract describes workload (ATPase) experiments, no inhibitor titrations |
| Vinnakota et al. 2016, Biophys J (PMC4776028), "Feedback regulation and time hierarchy of OxPhos in cardiac mitochondria" | PMC, not an open licence | Rat heart mitochondria, pyruvate, steady states over [ATP], [ADP], [Pi] | Abstract describes substrate/product sweeps, no inhibitor titrations |
| Tepp 2011 BBA 1807:1549 (thesis reprint, TalTech) | open (thesis) | FCC by inhibitor titration, isolated rat heart mitochondria, Table 2 | RCR >= 6 (the project's earlier reading), below the 10 cutoff; reference-only. Also derived FCCs only, curves are figures |
| PMC13722159, Ann N Y Acad Sci 2026 (CC BY) | open | Respirasomes in cardiac mitochondria, hypertensive rat | No rotenone or CAT curves; no RCR |
| PMC13163053, Cells 2026 (CC BY) | open | ATP effect on cytochrome c oxidase, rat tissue | No titration with the five inhibitors; no RCR >= 10 |
| PMC6964030, Nat Metab (Ca-sensitive ATP production) | open | RCR 12.3 reported (pyruvate/malate, 37 C) | Skeletal muscle mitochondria; no inhibitor titration |
| PMC3907505, PLoS One (Intralipid, complex IV) | CC BY | Rat heart; rotenone, antimycin, azide as single doses | Single doses, not titrations; no RCR |
| PMC6777831, PLoS One (propofol inhibition) | CC BY | Rat heart and skeletal muscle homogenates; propofol titration | Homogenates, a different inhibitor, no RCR |
| PMC12756878, Exp Physiol 2026 (CC BY) | open | Respirometry protocols and coupling indices | Mouse tissue; no rat heart titrations |
| PMC4412265, PLoS One (idealised states 3 and 4) | open | Skeletal muscle, RCR 10 quoted from literature | Not heart titrations |
| PMC2447884, J Biomed Biotechnol 2008 | open | Review of metabolic control analysis | Review; no raw curves |
| PMC5460290 (mouse heart, temperature), PMC9540814 (RCR 9.5) | open | Other species or RCR below 10 | Mouse; RCR 9.5 below cutoff |
| Zenodo 10.5281/zenodo.3679374 etc. | open | Dataset hits for the queries | Not heart inhibitor titrations |
Every other open-access hit in the 159 screened was a toxicology, drug or disease paper using single inhibitor doses in a respiratory protocol, a review, or non-rat / non-heart.

## Could not read (most likely place to find real candidates)
| Source | Why | Note |
|---|---|---|
| Doussiere, Ligeti, Brandolin, Vignais 1984, BBA 766:492 (CAT in rat heart) | Paywalled | Rat heart ANT titration; RCR unknown |
| Moreno-Sanchez et al. 1991, BBA 1060:284 | Paywalled | NAD-linked substrates; tissue not checked |
| Gellerich, Kunz, Bohnensack 1983 BBA 722:381; Gellerich et al. 1990 FEBS Lett 274:167 | Paywalled | Liver or heart not checked |
| Wu et al. 2007 and other Beard/Bazil supplements | Supplement not downloaded (needs your approval) | Model papers; data may reuse the published sources above |
| Kuznetsov / Saks heart mitochondria papers | Only the thesis (Tepp) was readable | Skinned fibre and cardiomyocyte work is not isolated mitochondria |

## What this means
**2026-11-13:** the Rossignol route is closed: both papers report heart RCR 5.1, below 10. Remaining candidates are the paywalled rows above (Doussiere 1984, Moreno-Sanchez 1991, Gellerich 1983/1990) or a Beard-lab dataset (their isolated heart preps report RCR >= 10).

_Earlier text, kept for the record:_ The raw inhibitor curves that would pass the admission rules are most likely in the Rossignol 1999 and 2000 papers (rat heart, same lab and protocol). Both are readable only by someone who can open the journal pages. Either (a) you open them and read the RCR sentence and the heart curves for me, (b) you drop the PDFs in `~/Downloads`, or (c) the titration test stays CANNOT_VERIFY. Until then no curve can be admitted.
