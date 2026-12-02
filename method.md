# Method: alert-archaeology run on awesome-prometheus-alerts

Study date: 2026-12-02. Analyst run on Stephen Ternes's behalf (AspectIQ).

## 1. Corpus

| Item | Value |
|---|---|
| Corpus | samber/awesome-prometheus-alerts, https://github.com/samber/awesome-prometheus-alerts |
| Commit | `bd0f4458b7fa7dc8603cac0c30d5215155d40e39` (committed 2026-12-01T19:45:36Z), shallow clone |
| Input used | `dist/rules/**/*.yml` (123 generated Prometheus rule files, one per exporter, generated from `_data/rules.yml`) |
| Rules parsed | 1,233 alerting rules from 122 files, covering 104 service directories |
| Rules that failed to parse | 0 |
| Files skipped | 1: `dist/rules/zookeeper/cloudflare-kafka-zookeeper-exporter.yml`. It has `rules:` with no entries (0 alerts), so nothing was lost. |
| Cross-check | `grep -rh "^\s*- alert:" dist/rules \| wc -l` gives 1,233, matching the tool's count. |

`_data/rules.yml` (the source the `dist/` files are generated from) was not run separately: it is not in Prometheus rule-file format, and the `dist/` files are its rendered output.

### License

The repository is dual-licensed (LICENSE file at the commit above):

- **Alert rules and content (`_data/rules.yml`, `dist/rules/`, `README.md`): Creative Commons Attribution 4.0 International (CC BY 4.0).** https://creativecommons.org/licenses/by/4.0/
- Site source code (`site/`): MIT.

**Verdict: republishing aggregate statistics and short quoted example rules is allowed.** CC BY 4.0 permits sharing and adapting for any purpose, including commercial, provided we:

1. give appropriate credit (author: Samuel Berthe and contributors; title: awesome-prometheus-alerts),
2. link to the license (CC BY 4.0),
3. indicate if changes were made (we quote rules as published and report derived statistics; say so),
4. not suggest the licensor endorses us or our use.

The repo's `CITATION.cff` asks users to cite it as "samber/awesome-prometheus-alerts: Collection of Prometheus alerting rules", author Samuel Berthe, DOI 10.5281/zenodo.21604506. Suggested credit line (used in the article):

> Alert rules from [awesome-prometheus-alerts](https://github.com/samber/awesome-prometheus-alerts) by Samuel Berthe and contributors, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Statistics are derived from commit bd0f445; example rules are quoted unchanged. No endorsement implied.

### Optional second corpus: not used

kubernetes-monitoring/kubernetes-mixin (commit `45280e6b4236e55140db98bd423ac9f5c480be98`, Apache-2.0) ships its alerts as jsonnet only. The rendered `prometheus_alerts.yaml` is produced by `make` and is not committed (only unit-test YAML under `tests/`). Rendering it would mean installing and running jsonnet tooling on untrusted code, so it was skipped as "not quick".

## 2. Tool

- alert-archaeology 0.1.0 (`D:\AspectIQ\tools\alert-archaeology\alert_archaeology.py`), unmodified.
- Python 3.13.13 on Windows 11, run with `python -I` (isolated mode).
- Input mode: `--prometheus` (Prometheus rule files). No `--alertmanager` config exists for template rules, so routing could not be resolved.

## 3. Commands (all reproducible)

Run from Git Bash. `$CORPUS` is a fresh, empty directory under `%TEMP%`.

```bash
# 1. Clone the corpus into a new empty temp directory (untrusted data, never executed)
CORPUS=$(mktemp -d "$TEMP/corpus-XXXXXX")
git clone --depth 1 https://github.com/samber/awesome-prometheus-alerts.git "$CORPUS/apa"
git -C "$CORPUS/apa" checkout bd0f4458b7fa7dc8603cac0c30d5215155d40e39   # pin if HEAD has moved (needs a full clone)
cat "$CORPUS/apa/LICENSE" "$CORPUS/apa/CITATION.cff"

# 2. Run the tool (unmodified) on the generated rule files
cd /d/AspectIQ/research/alert-corpus-study-2026/raw
python -I /d/AspectIQ/tools/alert-archaeology/alert_archaeology.py \
  --prometheus "$CORPUS/apa/dist/rules" -o report.md --json report.json --csv-out inventory.csv
# prints: 1233 alert definitions: keep 0, fix 1220, drop 13 (suggested). Files not read: 1.

# 3. Compute every statistic in stats.json from the tool's JSON
cd /d/AspectIQ/research/alert-corpus-study-2026
python -I compute_stats.py raw/report.json "$CORPUS/apa/dist/rules" > stats.json

# 4. Draw the hand spot-check sample (seeded, 10 rules)
python -I spot_check_sample.py raw/report.json
```

`compute_stats.py` reads only the tool's JSON, plus the corpus YAML as text for two cross-checks the JSON cannot answer (threshold-reason annotation keys, and YAML comment blocks above each rule). Re-running steps 2 and 3 produced an identical `stats.json` apart from the tool's `generated_at` timestamp (checked with `diff`).

Note: `raw/report.json`, `raw/report.md` and `raw/inventory.csv` contain absolute local file paths (including the Windows user folder). Strip or regenerate them before publishing the raw files.

## 4. Definitions used in stats.json

| Stat | Definition |
|---|---|
| OTel naming flag | Rule has the tool's `OTEL_METRIC` flag (metric name in its OTel mapping table) or `LABEL_RENAME` flag (filters or groups on a label key that maps to an OTel resource attribute). |
| Unit trap | Tool's `UNIT` flag: percent threshold where the OTel metric is a 0-1 ratio, ms vs s, MB/GB vs bytes, or a unit conversion inside the query (`* 100`, `/ 1024`, ...). |
| No owner | Tool's `NO_OWNER` flag (no owner/team label and no resolvable route). |
| Threshold without recorded reason | Rule has a numeric threshold the tool extracted, and no `threshold_reason`/`reason`/`rationale`/`why` annotation. The corpus has zero such annotations. |
| Comment rationale | A `#` comment block directly above the `- alert:` line (non-empty), and whether it mentions threshold/default/adjust/tune/baseline. Counted by `compute_stats.py`, not by the tool. |
| Top metrics / labels | Counted once per rule from the flag detail text. |

## 5. Limits (read before citing)

- **These are templates, not production rules.** Every rule lacks an owner label and none has a route, because the corpus is a copy-paste library. The 100% "no owner" figure says nothing about anyone's production estate. It is reported only so the tool's behaviour is visible, and should be framed as expected.
- **Every flag is a heuristic.** The tool extracts metric names, label keys and thresholds with pattern matching, not a PromQL parser. Its OTel metric table is deliberately small (about 30 patterns: node_exporter, cAdvisor, kube-state-metrics restarts, Prometheus client libraries, Micrometer, JVM, `up`, Datadog Agent).
- **4.9% is a floor, not an estimate.** 1,172 rules (95.1%) reference no metric in the tool's table. That means "unknown", not "safe". Even among the 43 rules that use node_exporter metrics, only 18 were flagged: inode, vmstat, hwmon, timex, md, edac, conntrack and similar metrics are not in the table.
- **"What breaks" depends on the collection path.** If you keep the exporters and scrape them with the OpenTelemetry Collector's Prometheus receiver, then remote-write to a Prometheus-compatible store, most metric names survive and `up` still exists. Metric names change when you replace exporters with OTel receivers (hostmetrics, kubeletstats, k8s_cluster, database receivers). Label keys change when resource attributes are stored as `k8s_namespace_name`-style labels or in an OTel-native backend. `job` and `instance` keep their keys under Prometheus OTLP ingestion but get new values (`job` becomes `service.namespace/service.name`, `instance` becomes `service.instance.id`).
- **`instance` flags are the weakest label flags.** The tool itself notes that OTel-to-Prometheus exporters still emit `instance`. Excluding rules whose only label flag is `instance`, the label-rename count drops from 305 to 243 (19.7%).
- **`NO_DATA` is about an OTel migration specifically.** It flags rules that go quiet when their series disappear and that reference names the tool thinks will change. Most PromQL threshold rules go quiet on missing data anyway; the point is that a rename looks the same as a healthy system.
- **`DUPLICATE` is not meaningful for this corpus.** The library deliberately ships warning/critical tiers, 4xx/5xx pairs, read/write pairs, and alternative exporters for the same service (Cortex vs Mimir, HAProxy v1 vs v2). 73 of the 112 duplicate groups differ in threshold or severity; most of the rest differ only in a label value. The spot check found 0 of 5 duplicate flags correct as "merge or drop" advice. Duplicate counts are reported for completeness and should not be quoted as a finding.
- **`MAGIC_THRESHOLD` (14 rules) is noisy here.** Several flagged values are round in their own units (24 hours, 14 days, 180 seconds, 512 bytes), an equality match on GPU error codes (XID 48), or HTTP status boundaries (199). Others (etcd's 0.15 s, 1.05, 2.5) are fair questions.
- **Thresholds are extracted, not understood.** In 39 rules the tool reported a `> 0` guard clause as the threshold instead of the real comparison (see Tool issues). Threshold-dependent flags (UNIT percent checks, MAGIC_THRESHOLD) can be wrong on those rules.
- **Rules were not executed** against any data. Nothing here says whether a rule would fire.

## 6. Hand spot check

**Sample:** 10 rules drawn with `random.seed(2026)` from the 585 rules that have at least one flag other than `NO_OWNER` (`spot_check_sample.py`). Every non-owner flag on each rule was judged against the rule's expression and the exporter's documented labels: is the flag factually right about this query, and does it point at a real OTel migration risk?

| # | Rule | Flag | Verdict | Why |
|---|---|---|---|---|
| 1 | CouchdbReplicatorConnectionWorkerCrashing | DUPLICATE (of ...OwnerCrashing) | Wrong | Filters `metric="worker_crashes"` vs `owner_crashes`: two different failure counters. |
| 2 | IstioPilotHighPushErrorRate | UNIT (`*100`) | Correct | Error ratio multiplied by 100 and compared to 5. Rewriting it on a 0-1 ratio metric without the `*100` would need `0.05`. |
| 3 | SolrQueryErrors | DUPLICATE (of SolrReplicationErrors) | Wrong | `category="QUERY"` vs `category="REPLICATION"`. |
| 4 | ThanosCompactBucketHighOperationFailures | LABEL_RENAME (job) | Correct | Selects `job=~".*thanos-compact.*"`; under OTLP ingestion `job` is derived from service.namespace/service.name, so the regex depends on new values. |
| 4 | | UNIT (`*100`) | Correct | Percent of a ratio, compared to 5. |
| 4 | | NO_DATA | Correct | Plain threshold with no absence check; goes quiet if the job value changes. |
| 4 | | DUPLICATE (of ThanosStore...) | Wrong | Different component (`thanos-compact` vs `thanos-store`). Also: tool reported the threshold as `> 0` (guard clause) instead of `> 5`. |
| 5 | CortexFrontendQueriesStuck | LABEL_RENAME (job) | Correct | `sum by (job)`: grouping key value changes under OTLP ingestion. |
| 5 | | NO_DATA | Correct | No absence check. |
| 6 | MimirGossipMembersCountTooHigh | OTEL_METRIC (`up`) | Correct, context-dependent | `up` disappears only if targets push OTLP; it remains if the Collector scrapes them. The tool's note says this. |
| 6 | | LABEL_RENAME (job) | Correct | `job=~".*(mimir\|cortex).*"` selector. |
| 6 | | NO_DATA | Correct | No absence check. |
| 6 | | DUPLICATE (of ...TooLow) | Wrong | Opposite conditions (`>` vs `<`); a deliberate pair. |
| 7 | TraefikServiceDown | LABEL_RENAME (service -> service.name) | Wrong | `service` here is Traefik's own routing service, a metric attribute, not the OTel `service.name` resource attribute. |
| 7 | | NO_DATA | Correct | `count(...) by (service) == 0` returns nothing when there are no series, so it can never fire on a missing service. True with or without OTel. |
| 8 | OpensearchDiskLowWatermarkReached | LABEL_RENAME (cluster, instance, node) | Wrong (partly) | `cluster` and `node` are OpenSearch cluster/node names, not `k8s.cluster.name`/`k8s.node.name`. Only `instance` is right. |
| 8 | | UNIT (`*100`) | Correct | Percent compared to 85. |
| 8 | | NO_DATA | Correct | No absence check. |
| 8 | | DUPLICATE (of ...HighWatermark) | Wrong | Deliberate 85% / 90% tiers. |
| 9 | ThanosRuleConfigReloadFailure | LABEL_RENAME (job, instance) | Correct | `avg by (job, instance)`. |
| 9 | | NO_DATA | Correct | No absence check. |
| 10 | SipExporterDialogsMissingRtpHigh | LABEL_RENAME (instance) | Correct | `by (instance, ...)` and `on (instance, ...)`. |
| 10 | | NO_DATA | Correct | No absence check. |

**Result: 24 flags on 10 rules; 17 correct, 7 wrong. Observed false-positive rate 29% (7/24).**

- By flag: DUPLICATE 0/5 correct; LABEL_RENAME 5/7; UNIT 3/3; NO_DATA 7/7; OTEL_METRIC 1/1 (context-dependent).
- **Excluding DUPLICATE, 2 of 19 flags were wrong (11%).** Both wrong label flags come from the same cause: the tool treats common label names (`service`, `cluster`, `node`) as OTel resource attributes even when an exporter uses them for its own domain objects. Across the corpus, `server` (11 rules), `cluster` (8), `zone` (6), `node` (6) and `service` (4) are the keys most exposed to this.
- A sample of 10 rules is small. Treat the rate as indicative, not as a measured precision.

## 7. Tool issues found

Not fixed (per instructions). Minimal repro file used: four rules in one group.

```yaml
groups:
- name: repro
  rules:
  - alert: LowerCase
    expr: sum(rate(app_errors_total[5m])) by (instance) > 1
  - alert: UpperCase
    expr: sum(rate(app_errors_total[5m])) BY (instance) > 1
  - alert: GuardClause
    expr: (rate(node_network_receive_bytes_total[5m]) / node_network_speed_bytes > 0.8) and node_network_speed_bytes > 0
  - alert: ArithmeticThreshold
    expr: (time() - pg_stat_user_tables_last_autoanalyze) > 24 * 60 * 60 * 10
```

Run: `python -I alert_archaeology.py -q --prometheus repro.yml -o r.md --json r.json`

Observed:

| Rule | metrics | label_keys | threshold | flags |
|---|---|---|---|---|
| LowerCase | `app_errors_total` | `instance` | `> 1` | NO_OWNER, LABEL_RENAME, NO_DATA |
| UpperCase | `app_errors_total`, **`instance`** | **(none)** | `> 1` | NO_OWNER only |
| GuardClause | ... | | **`> 0`** (expected `> 0.8`) | ... |
| ArithmeticThreshold | ... | | **`> 24`** (expected `> 864000`) | NO_OWNER, **MAGIC_THRESHOLD (24)** |

### Issue 1 (bug): upper-case PromQL grouping keywords are not recognised

PromQL keywords are case-insensitive, and `BY (...)`, `ON (...)`, `WITHOUT (...)` are valid. `_GROUPING_RE` in `alert_archaeology.py` matches only lower case (`\b(by|without|on|ignoring|group_left|group_right)\s*\(`). With upper-case keywords:

- the label names inside the parentheses are reported as **metric names** (`instance` appears in `metrics`),
- they are missing from `label_keys`, so `LABEL_RENAME` is not raised,
- `NO_DATA` is then not raised either, because no "changing name" was found.

`promql_metrics` already lower-cases names before checking `_PROM_KEYWORDS`, so `AND`/`OR` are handled; only the grouping regex is case-sensitive. Fix: compile `_GROUPING_RE` with `re.I` (and check `_MATCHER_RE`/`promql_label_keys` use the same).

Impact on this corpus: 15 rules use upper-case keywords. Lower-casing them in a scratch copy of the corpus (tool unchanged) raised LABEL_RENAME from 305 to 313, NO_DATA from 330 to 336, and the "any OTel naming flag" count from 326 to 332. All published numbers use the unmodified run, so they slightly undercount.

### Issue 2 (weakness): threshold taken from a guard clause or a partial product

`promql_threshold` picks the comparison at the lowest nesting depth, earliest first. Two common patterns defeat it:

- `(<ratio> > 0.8) and <denominator> > 0`: the `> 0` guard sits at depth 0, so it wins over the real threshold inside parentheses. 39 rules in this corpus have a reported threshold of 0 while their query contains a non-zero comparison (listed in `stats.json` under `known_issue_threshold_from_guard_clause`), for example HostUnusualNetworkThroughputIn, HostSwapIsFillingUp and ThanosCompactBucketHighOperationFailures.
- `> 24 * 60 * 60 * 10`: `_CMP_RE` stops at the first number, so the threshold is reported as 24 and flagged as a magic threshold (PostgresqlTableNotAutoAnalyzed).

Consequences: wrong threshold in the report and CSV, missed UNIT percent checks, and spurious MAGIC_THRESHOLD flags. Possible fixes: skip comparisons against 0 when another comparison exists, prefer the comparison whose left side contains the rule's main metric, and evaluate simple constant arithmetic on the right-hand side.

### Issue 3 (design gap, for the backlog): duplicate detection ignores `for:` and label values

`MimirCompactorNeverRunCompactionWarning` and `...Critical` have identical expressions and differ only in `for:` (6h vs 12h) and severity. The tool calls them exact duplicates and suggests **drop** for one. Near-duplicate detection also groups rules that differ only in a label value (4xx vs 5xx, read vs write, `worker_crashes` vs `owner_crashes`). Including `for:`, severity and matcher values in the comparison would remove most of these.

### Issue 4 (minor): label keys treated as resource attributes regardless of exporter

`service`, `cluster`, `node`, `server`, `zone` are mapped to OTel resource attributes even when an exporter uses them for its own objects (Traefik services, OpenSearch clusters and nodes). Consider downgrading these to an "ask" or adding a per-metric-prefix exception list.
