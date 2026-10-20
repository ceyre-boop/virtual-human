# Digitized data provenance

- Source: Beard 2005 (PLoS Comput Biol 1:e36) Figs 4A-D and 5, native 200-ppi JPEG rasters extracted with
  `pdfimages -png` (copies in `source_figures/`). They replot the Bose et al. 2003 (J Biol Chem 278:39155,
  doi 10.1074/jbc.M306409200) isolated rat cardiac mitochondria data.
- Why not Bose 2003 directly: the JBC/ScienceDirect PDFs return 403 and Europe PMC lists it as subscription-only.
  Beard's original MATLAB code is not public (the JSim `.proj`/`.mod` and the CellML contain no experimental data).
  If you have the Bose PDF, re-run the digitizer on its figures and compare.
- Tool: `tools/digitize.py` + `tools/run_digitize.py`. Axes calibrated from the plot frame (assumes the outermost
  tick labels sit on the frame; no tick marks resolve at this size), markers located by their interiors
  (white hole = circle, gray fill = triangle), curves traced column by column.
- Error per value: sqrt(0.29 px quantization^2 + 0.5 px frame localisation^2 + marker-centre term), converted to
  data units. Marker-centre term: 0.3 px circles, 1.0 px triangles (centroid vs bbox convention), 1.5 px for
  tiny/overlapped interiors, +1 px at frame edges. Curve points also carry the x-uncertainty times local slope
  and an interpolation term (linear vs local quadratic).
- Coverage is partial: markers that the detector could not isolate (overlaps, tiny interiors) are NOT filled in by
  eye; they are simply absent. Points whose paper curve could not be traced are skipped.
