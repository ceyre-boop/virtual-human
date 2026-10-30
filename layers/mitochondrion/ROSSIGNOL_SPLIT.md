# Rossignol round: fit vs held-out split

Committed BEFORE any value is read from Rossignol 2000 (Biochem J 347:45-53, PMC1220929) or Rossignol 1999 (J Biol Chem 274:33426-33432).

- **Fit data:** none. The Wu 2007 refit was frozen and scored in `FIT_RESULTS.md` (`fec24dd` plan). No Rossignol value is used to fit anything.
- **Held-out (rat heart first):** every Rossignol rat-heart threshold curve (Complex I, III, IV, and any other complex titrated in heart mitochondria). Scored once per model, no tuning after seeing them.
- **Contaminated:** Complex IV threshold (already used to choose between Beard 2005 and Wu 2007). Stays marked contaminated; reported, not counted toward PASS.
- **Reference only:** other tissues (skeletal muscle, liver, brain, kidney) from the 1999 paper; not scored against the heart models.
- **Digitization:** plot digitizer, error stored with each value.
