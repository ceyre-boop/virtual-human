"""Collins/Bazil 2016 (Beard-lab MATLAB). Reality-check only: it runs through Octave one scenario at a time, far too slow
for a 1000-patient population, so the pipeline refuses it rather than pretend."""


class CollinsEngine:
    name = "collins2016"
    activities: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()

    def phenotype(self, activity, conditions=None):
        raise NotImplementedError("collins2016 is scored by the reality check only (Octave, scripts in the repo notes); it cannot drive a population")
