# Capacity facts: what X_C1, X_C3, X_C4, X_F1 are, where they came from, and what temperature does

Facts only, gathered 2026-11-10. No fitting, no model run. Quotes are verbatim from the papers; arithmetic on quoted numbers is labelled as arithmetic. Anything not read is listed at the end.

## 1. Wu, Yang, Vinnakota, Beard 2007, J Biol Chem 282:24525 (open access, read in full on jbc.org)

### What the parameters are (from the repo CellML, `src/cell/organelles/mitochondrion/model_wu2007/wu_yang_vinnakota_beard_2007.cellml`, resolved through `generated.py`)

| Parameter | Rate law in the model | Units in the CellML |
|---|---|---|
| X_C1 | `J_C1 = X_C1*(K_app_C1*NADH_x*COQ_x - NAD_x*QH2_x)` | mol s-1 (L mito)-1 M-2 |
| X_C3 | `J_C3 = X_C3*(1+PI_x/k_PI_1)/(1+PI_x/k_PI_2)*(sqrt(K_app_C3)*Cox_i*sqrt(QH2_x) - Cred_i*sqrt(COQ_x))` | mol s-1 (L mito)-1 M-1/2 |
| X_C4 | `J_C4 = X_C4*O2_x/(O2_x+k_O2)*exp(F*dPsi/RT)*Cred_i/cytC_tot*(K_app_C4^(1/2)*Cred_i*O2_x^(1/4) - Cox_i)` | mol s-1 (L mito)-1 M-1 |
| X_F1 | `J_F1 = X_F1*(K_app_F1*ADP_x*PI_x - ATP_x)` | mol s-1 (L mito)-1 M-1 |

Reading of the equations: for Complex I and ATP synthase the flux is a rate constant times (apparent equilibrium constant x reactants minus products). X is a mass-action rate constant, not a Vmax. The maximal flux of such a step depends on the concentrations and on the driving force, so "capacity" is not a number you can read off X. Complex IV additionally carries a saturable O2 term and a membrane-potential factor; Complex III carries a Pi-dependent factor.

### Where the values came from (quotes)

- "All enzyme and transporter activities are treated as adjustable parameters, with values estimated based on comparison with experimental data. In total, 35 parameter values are estimated."
- "With the exception of enzyme activity values, all parameter values are obtained from the literature." and "Enzyme activity values are treated as adjustable parameters".
- On the oxidative phosphorylation block: "the oxidative phosphorylation model parameter values are adjusted to ensure that the integrated model simultaneously matches the original data set used to identify the oxidative phosphorylation component and the kinetic data used to identify the tricarboxylic acid cycle model."
- Data: "The LaNoue et al. data were measured from isolated rat heart mitochondria in both resting state (state 2) and the active state (state 3)... The Bose et al. data were measured from isolated pig heart mitochondria in state 2 and state 3, with glutamate and malate as substrates." "A total of 31 parameters values are estimated based on comparison with 25 data curves measured in isolated cardiac mitochondria from two different laboratories." Estimation by "a Monte Carlo algorithm".
- Table 3 footnote a: "All mitochondria fluxes and enzyme maximal fluxes (Vmax values) are expressed in units of mass/unit of time/unit of mitochondrial (mito) volume."
- Table 3 footnote c: "Parameters for which sensitivity is less than 1% correspond to enzyme activities for reactions maintained near equilibrium." And in the text: "Of the 31 adjustable parameters, six are found to have sensitivities to the data of less than 1%... These activities are estimated to be high enough to maintain the reactions near equilibrium, and small changes in parameter value are not expected to have a significant impact on model predictions."
- Table 3 sensitivities (relative change in mean squared error for a 10% change): X_C1 0.173, X_C3 0.212, X_C4 0.217, X_F1 0.00180 (flagged c, near equilibrium), X_ANT 1.35.
- Temperature: "the incubation temperature is constant at 37 C" for Bose; and in the discussion "data of LaNoue et al. obtained at 28 C were used in concert with data from Bose et al. obtained at 37 C. As described in detail in the supplemental materials, the temperature effects on reaction thermodynamics were explicitly accounted for. However, since not enough data are available to develop a separate set of activity parameters for both data sets, the same enzyme activities are used for both temperatures. This fact may account for the systematic underprediction of the overall rate of oxidative phosphorylation measured at 37 C (see Fig. 4B)."
- Species mix: rat heart (LaNoue, 28 C) and pig heart (Bose, 37 C). "Kinetic parameters for citrate synthase were obtained from studies on enzyme obtained from rat liver and bovine heart."

### Values: paper versus repo (a discrepancy to resolve, not resolved here)

| Parameter | Paper Table 3 | Repo CellML initial value |
|---|---|---|
| X_C1 | 2.47e4 | 3.236e4 |
| X_C3 | 6.65e-1 | 7.908e-1 |
| X_C4 | 9.93e-5 | 1.076e-4 |
| X_F1 | 5.95e3 | 8.120e3 |
| X_ANT | 7.27e-3 | 7.522e-3 |

The repo CellML header says it "runs in OpenCell and COR to replicate the results of the original MATLAB code" (generated 15/12/2009). Why its values differ from the 2007 Table 3 is not stated in anything read; the supplement was not read.

### What this says about spare capacity
- The paper does not report a measured maximal activity or a capacity-to-flux ratio for Complexes I, III, IV or ATP synthase. Their activities are fitted constants.
- For ATP synthase the data constrain the value only from below ("high enough to maintain the reactions near equilibrium"; sensitivity 0.0018). Its spare capacity is a consequence of that modelling choice, not a measurement.
- For X_C1, X_C3, X_C4 the sensitivities (0.17-0.22) are small but not flagged as near-equilibrium; they were fitted to steady-state and time-course data that carry no inhibitor-titration information (consistent with `IDENTIFIABILITY.md`).

## 2. Vinnakota et al. 2016, Biophys J 110:972 (PMC4776028, read in full) and Bazil et al. 2016, Biophys J 110:962 (PMC4776027, main text read)

### Measurement conditions (Vinnakota)
- "Mitochondria were isolated from 12- to 15-week-old Wistar rat hearts by differential centrifugation." "Citrate synthase activity was determined in the preparation using Srere's method (29) and a mitochondrial concentration equivalent to 0.337 U CS activity/mL was employed for all experiments."
- "The flux of respiration at 37 C was measured in an Oroboros Oxygraph 2K." Substrates: 2.5 mM pyruvate, 0.5 mM malate, 1 or 5 mM Pi, pH 7.2, 107 mM KCl.
- Membrane potential "was computed assuming a Nernst equilibrium distribution... and a matrix water space of 1 uL/0.674 U CS."
- JO2 is reported per unit of citrate synthase (umol/min/U CS). Bazil's text gives the physiological workload range as "approximately equal to 35-115 nmol O2/min/U CS".
- Fitted half-saturations: K_ADP = 31.38 +- 7.56 uM and K_Pi = 1.14 +- 0.22 mM (JO2 = Vmax [ADP][Pi]/((K_ADP+[ADP])(K_Pi+[Pi]))).
- Other statements: F1Fo ATPase free-energy span "<3 kJ/mol, which places this reaction closer to equilibrium compared to the adenine nucleotide translocator"; n_A "estimated to be 8:3 based on structural information for the mammalian enzyme"; the phosphorylation subsystem (ATP synthase, ANT, phosphate carrier) "is the fastest component of OxPhos".
- Complex III and Pi: "Respiration measurements show no difference in complex III activity due to [Pi]... disproving the hypothesis that phosphate directly affects the activity of complex III in cardiac mitochondria." The Wu 2007 and Beard 2005 rate law for J_C3 contains exactly such a Pi factor (k_PI_1, k_PI_2).

### Capacity and control values (Bazil)
- Bazil's model (Beard 2005 framework with new descriptors, fit to the Vinnakota data) Table 1: EtotC1 1.67e-4 mol/L mito, EtotC3 1.58e-3 mol/L mito, XC4 8.91e-2 mol/s/L mito, EtotANT 1.41e-1 mol/L mito, Xleak 1.78e3. These are fitted values of a different model, not measurements; units differ from Wu's X.
- Flux control coefficients were computed (not measured) for the same model; Fig. 4 shows them versus workload (values only in the figure, not in the text). Text: "there is no single rate-limiting step"; "For high Pi (Fig. 4 A), the control profile is qualitatively, and in many cases quantitatively, similar to that reported previously using an experimental approach"; "Of all the respiratory complexes, complex III has the highest control coefficient when the workload is high"; and, in the figure legend, "For reaction close to equilibrium such as PiC and F1FO ATP synthase, the flux control coefficient is close to zero." These coefficients are on an ATPase-driven respiratory flux, not on clamped-ADP state 3.
- So near-zero control for ATP synthase and the Pi carrier is a designed feature of the Beard-family models (near-equilibrium treatment), stated by the authors, not an accident of our scoring.

## 3. Temperature

Searched (Europe PMC, open access, 149 candidate full texts screened for a sentence naming a specific complex or carrier together with a Q10, activation energy or Arrhenius value): **no open-access paper reporting per-complex Q10 or Arrhenius energy for mammalian heart mitochondria was found.** No single Q10 is assumed for all complexes. What exists is pathway- or state-level only, and from mouse:

| Source | Species / prep | Quantity | Values |
|---|---|---|---|
| PMC8947173, Stevic et al. 2022, Cells 11:989 (the record you named, pmid 35326440) | C57BL/6J mouse, isolated heart mitochondria, respirometry 6-37 C | whole respiration Q10, glutamate+malate+pyruvate | 6-37 C: 2.83; 25-37 C: 1.84; 6-25 C: 9.21 |
| same | same | whole respiration, succinate + rotenone | 6-37 C: 2.71; 25-37 C: 2.38; 6-25 C: 3.18 |
| same | same | Arrhenius break points | about 25 C in brain, about 20 C in heart (text: "around 25 C in both BM and HM but also at 10 C only in HM"; later "around 20 C in HM") |
| PMC5460290, Lemieux, Blier, Gnaiger 2017, Sci Rep | C57BL/6N mouse, permeabilized heart fibers, Oroboros | Complex IV capacity (TMPD/ascorbate), median Q10 | 25-37 C: 1.77 (x1.99); 30-37 C: 1.77; 4-25 C: 2.40; extrapolated CIV E0: 1.66 (25-37 C) |
| same | same | pathway states | NADH-linked OXPHOS (PGM P) 25-37 C: 1.42; PM P: 1.95; GM P: 1.39; leak (N L PM) 25-37 C: 1.76, 30-37 C: 1.01; text: S-ETS 1.9 between 30 and 37 C, "similar to results reported for heart mitochondria from guinea pigs (2.3) and rabbits (1.9)" |

Context from the reference data: Tepp 2011 measured at 25 C, the PMC8583836 respiration at 26 C (Complex V assay at 30 C, other assay temperatures not stated in the text read), Rossignol at 30 C, Wu's LaNoue data at 28 C and Bose at 37 C; the models use one set of activities for 28 and 37 C. Between 25 and 37 C the whole-respiration Q10 in mouse heart is 1.4-2.4 depending on substrate and state, so the 25-37 C correction to respiration is roughly 1.5- to 3-fold. The 12 C gap in activity assays is not a 20-40x effect.

## 4. Citrate-synthase (CS) normalization: what the numbers allow

Measured in the same open-access control preparation (PMC8583836 Tables 2 and 4: adult male Wistar rat heart mitochondria, n = 15-20, nmol/min per mg protein): CS 1386 +- 28; Complex I 376 +- 13; III 2481 +- 141; IV 2616 +- 234; V 3068 +- 105; state-3 respiration (V3) 94 +- 2.4 with glutamate+malate, 211 +- 6.5 with succinate+glutamate, 265 +- 5 with palmitoylcarnitine+malate, 337 +- 5.5 with TMPD+ascorbate (26 C, 0.2 mM ADP).

Arithmetic on those numbers (not new measurements):
- Activity per unit CS (dimensionless in matching units): Complex I 0.271, III 1.790, IV 1.887, V 2.214. Protein cancels.
- V3 per CS: glutamate+malate 94/1386 = 68 nmol O2/min/U CS. Vinnakota/Bazil physiological range: 35-115 nmol O2/min/U CS (37 C, pyruvate+malate). Same order, measured in different labs, at different temperatures and substrates.
- Chain to model units: Vinnakota's "1 uL / 0.674 U CS" matrix water gives 0.674 U CS per uL matrix water. 35-115 nmol O2/min/U CS then equals about 0.39-1.29 mmol O2 s-1 (L matrix water)-1. The repo's model state-3 O2 flux J0 (clamped ADP 1.3 mM, `control_table.json`) is 0.83 (Wu published), 1.70 (Wu refit) and 1.69 (Beard) mmol s-1 (L mito)-1: the same range, within about 1.3x for the refit.
- Ratio of assay activity to measured state-3 O2 rate, assuming stoichiometries (1 NADH per half O2 for Complex I; 4 cytochrome c per O2 for III and IV; about 5 ATP per O2 for V) and that every assay reports nmol of its own substrate per min: Complex I about 2.0, III about 6.6, IV about 7.0, V about 6.5 times the glutamate+malate V3. These are the same 2-7x that Rossignol's thresholds imply (2.8, 4.5, 4.9, 7.4) and 10-40x below what the models' thresholds imply (80-120x, `predictions/model_selection/rossignol_heart_scores.json`).

What this shows: CS normalization can set the absolute capacity level without a protein-per-volume conversion, because Vinnakota fixes U CS per volume of matrix water and PMC8583836 gives activity per U CS. Conditions it depends on, none verified here: (a) CS assay temperature and method in both papers (Srere's method in Vinnakota; not stated in the text read for PMC8583836); (b) matrix water versus "mitochondrial volume" (the Wu model's W_x and the L mito basis differ by a factor not looked up); (c) assay stoichiometry and what each assay counts; (d) activity assays in disrupted mitochondria versus the model's coupled fluxes; (e) only one source for the complex/CS ratios.

## 5. Not read or not found
- Wu 2007 supplemental materials (parameter justification, Section C, temperature handling): not read.
- Vinnakota/Bazil Supporting Material (mmc1.pdf with Tables S1-S17, MATLAB code): PMC serves it behind a browser check that scripts cannot pass; a download through the browser was not made without your approval. IMAG wiki copy: not found by search.
- The Bazil Fig. 4 control-coefficient values (figure only).
- CS assay temperature and method in PMC8583836 and in Vinnakota (Srere's method named, temperature not in the text read).
- Per-complex Q10 or Arrhenius energies for rat or any mammalian heart: none found in open access (see section 3).
- LaNoue et al. 1970 and Bose et al. 2003 originals: not read.
