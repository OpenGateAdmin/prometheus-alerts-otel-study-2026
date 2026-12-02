# 1,233 Prometheus alert rules through an OpenTelemetry migration check

Open data and method behind the article [I ran 1,233 popular Prometheus alert rules through an OpenTelemetry migration check. Here's what breaks.](https://aspectiqops.com/prometheus-alerts-opentelemetry-study) by Stephen Ternes ([AspectIQ](https://aspectiqops.com)).

**Short version:** one rule in four (305 of 1,233) filters or groups on a label that OpenTelemetry renames or rebuilds (`job`, `instance`, `pod`, `namespace`). 163 hide a unit conversion in the query. 314 would go quiet, not loud, if a referenced name changed. The 61 rules with a known metric rename are a floor, not an estimate.

- [`findings.md`](findings.md): every headline number, with example rules
- [`method.md`](method.md): corpus, commit, commands, definitions, limits, hand spot check and tool issues
- [`stats.json`](stats.json): all statistics, produced by [`compute_stats.py`](compute_stats.py)
- [`raw/`](raw): the tool's full report, JSON and per-rule inventory CSV

Tool: [alert-archaeology](https://github.com/OpenGateAdmin/alert-archaeology) 0.1.0, unmodified. Every flag is a heuristic; read section 5 of `method.md` before citing.

## Attribution and licenses

The alert rules analysed here come from [awesome-prometheus-alerts](https://github.com/samber/awesome-prometheus-alerts) by Samuel Berthe and contributors, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (commit `bd0f4458b7fa7dc8603cac0c30d5215155d40e39`, DOI 10.5281/zenodo.21604506). Rule expressions in `raw/` and the examples in `findings.md` are quoted unchanged; the statistics are derived from them. This analysis is independent and is not endorsed by that project.

This repository's own text and data are licensed CC BY 4.0. The scripts (`compute_stats.py`, `spot_check_sample.py`) are MIT licensed.
