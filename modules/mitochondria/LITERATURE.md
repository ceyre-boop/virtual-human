# LITERATURE: has the ANT-dominated control in Beard 2005 / Wu 2007 been reported or fixed?

**Verdict: NEW (provisional), for the Beard-family models only.** In the texts I could read, no paper reports flux control concentrated on the ANT for the Beard-lab models at clamped-ADP state 3, and none refits or repairs it. Absence in what I read is not proof of absence: see "Not read / limits".

**Scope narrowed (2026-11-10).** The threshold effect is reproduced by other OXPHOS models, so the missing threshold and the ANT-dominated control are not a property of OXPHOS models in general. Korzeniewski & Mazat 1996 (Biochem J 319:143, PMC1217747; abstract read): "These curves, which mimic the effect of mitochondrial complex deficiencies on oxidative phosphorylation, show a threshold effect, which is reproduced by the model", after parameters were adjusted to experimental state-3 flux control coefficients. Heiske et al. 2017 (FEBS J, PMID 28646582; abstract read): the model "was able to reproduce experimental threshold curves for perturbations of the respiratory chain complexes, the F1F0-ATP synthase, the ADP/ATP carrier, the phosphate/OH carrier, and the proton leak". Our finding is therefore limited to the Beard-family models (Beard 2005 and Wu 2007 ANT-patched). Two caveats: only the abstracts were read, and both models were tuned to control or threshold data, so reproducing a threshold is not independent evidence about their structure. Neither model has been run here (`MODELS.md`).

Our finding (`predictions/finding.md`): at ADP 1.3 mM, ATP 0, O2 26 uM, the state-3 flux control coefficient on O2 consumption is 0.86 (Beard 2005), 0.43 (Wu 2007 patched), 0.37 (Wu fitted) for the ANT; measured in rat heart it is 0.04 +/- 0.02 (Rossignol 2000 Table 1).

Searched: Europe PMC (title, abstract, and full text where open) for Beard 2005, Wu 2007, Bazil/Beard/Vinnakota 2016 and papers citing, critiquing or refitting them, 2026-10-31. Full texts were read through PMC in a real browser session; keyword sentence extraction, then the surrounding text read.

## Papers

| Paper | What I read | Reports ANT-dominated control in the Beard-lab models? | Fixes it? |
|---|---|---|---|
| Beard 2005, PLoS Comput Biol. [PMC1201326](https://pmc.ncbi.nlm.nih.gov/articles/PMC1201326/) | full text | No flux control coefficients found. Its "relative sensitivities" are of the fit error to adjustable parameters, not flux control. | n/a |
| Wu, Yang, Vinnakota, Beard 2007, J Biol Chem. [doi:10.1074/jbc.M701024200](https://doi.org/10.1074/jbc.M701024200), [PubMed 17591785](https://pubmed.ncbi.nlm.nih.gov/17591785/) | abstract only (full text not retrieved) | The abstract does not mention flux control or the ANT. Unknown beyond that. | Unknown |
| Bazil, Beard, Vinnakota 2016, Biophys J. [PMC4776027](https://pmc.ncbi.nlm.nih.gov/articles/PMC4776027/) | full text | Computes flux control coefficients (ANT among them) while ATP demand rises through an external ATPase. States there is no single rate-limiting step; proton leak dominates near zero demand; ATPase has the highest control over about 25-80% of maximal flux; complex III is the highest respiratory complex at high workload; PiC and F1FO are near zero. It states the ANT enzyme content is the fourth-ranked sensitive parameter of its fit. The text I extracted gives no ANT control value. | No. It cautions that control coefficients do not necessarily reflect in vivo control. |
| Bazil, Buzzard, Rundell 2010, Biophys J. [PMC2793388](https://pmc.ncbi.nlm.nih.gov/articles/PMC2793388/) | full text | No control-coefficient analysis found (zero mentions). | n/a |
| Willis et al. 2018, human skeletal muscle (experimental, not a Beard-lab model). [PMC6919326](https://pmc.ncbi.nlm.nih.gov/articles/PMC6919326/) | abstract | Measured ANT flux control of 82% +/- 6% at 21 uM ADP, falling to 1% +/- 1% at saturating 2 mM ADP. Shows ANT control depends on ADP. Not a model paper. | n/a |
| Tseng and Wei 2022, review. [PMC9777548](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777548/) | full text, keyword pass | Lists Beard's OXPHOS model among kinetic models; no ANT-control finding or critique found. | No |
| Schmitz et al. 2011, review. [PMC4051289](https://pmc.ncbi.nlm.nih.gov/articles/PMC4051289/) | full text, keyword pass | Notes the relative sensitivity coefficient resembles MCA control coefficients; no ANT-control finding for these models found. | No |
| Tran, Loiselle, Crampin 2015, review. [PMC4552539](https://pmc.ncbi.nlm.nih.gov/articles/PMC4552539/) | full text, keyword pass | One ANT mention, no control finding. | No |
| Rossignol et al. 2000, Biochem J. [PMC1220929](https://pmc.ncbi.nlm.nih.gov/articles/PMC1220929/) | full text | Experimental, rat heart: ANT control coefficient 0.04 +/- 0.02 (Table 1). Not a model paper; it is our held-out comparison. | n/a |

## Not read / limits
- Wu 2007 full text and figures; Bazil 2016 Figure 4 (the ANT curve itself); Beard 2005 supplementary material.
- Collins 2016 (the repo's third model): no matching paper found in this search, so nothing is claimed about it.
- Dzbek and Korzeniewski 2008 ([PMC2662253](https://pmc.ncbi.nlm.nih.gov/articles/PMC2662253/)) appeared in the search; it is a different group's model and was not read.
- Paywalled and CAPTCHA-gated sources (ScienceDirect) were not accessed. Keyword extraction can miss a passage that does not use the words I searched for.
- Bazil 2016 drives respiration with an external ATPase, not a clamped-ADP state 3, so its control profile is not the same experiment as ours.
