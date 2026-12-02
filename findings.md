# Findings: 1,233 popular Prometheus alert rules through an OpenTelemetry migration check

Corpus: [samber/awesome-prometheus-alerts](https://github.com/samber/awesome-prometheus-alerts) at commit `bd0f445`, alert rules licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (Samuel Berthe and contributors). Tool: [alert-archaeology](https://github.com/OpenGateAdmin/alert-archaeology) 0.1.0, unmodified. Every number below is in `stats.json`; commands are in `method.md`. Example rules are quoted unchanged from the corpus.

**Read first:** these are copy-paste templates, not anyone's production rules. All flags are heuristics, and "what breaks" depends on how you collect metrics after the move (see method.md, section 5).

## Headline numbers

| Measure | Rules | % of 1,233 |
|---|---|---|
| Rules parsed (0 parse failures; 1 empty file with no rules) | 1,233 | 100% |
| At least one OTel naming flag (metric name or label key) | 326 | 26.4% |
| ...metric name in the tool's OTel mapping table | 61 | 4.9% (a floor: 95.1% use metrics the table doesn't know) |
| ...filters or groups on a label OTel renames or re-derives | 305 | 24.7% |
| ...same, ignoring rules whose only such label is `instance` | 243 | 19.7% |
| Unit trap (conversion inside the query, or percent vs ratio) | 163 | 13.2% |
| Goes quiet, not loud, if a referenced name changes (`NO_DATA`, fix) | 314 | 25.5% |
| Metric name, label or unit flag (any of the three) | 430 | 34.9% |
| Has a numeric threshold | 1,191 | 96.6% |
| ...with a machine-readable reason (`threshold_reason` etc.) | 0 | 0% |
| ...explained instead in a YAML comment above the rule | 356 | 28.9% |
| No owner or team label (expected: these are templates) | 1,233 | 100% |
| Tool suggestion: keep / fix / drop | 0 / 1,220 / 13 | |

Other flags: magic threshold 14 (1.1%, noisy, see method.md), duplicate 277 (22.5%, not meaningful for a template library), schedule 0, stale 0, disabled 0. Hand spot check of 10 random flagged rules: 24 flags, 7 wrong (29%); excluding duplicate flags, 2 of 19 wrong (11%).

**Top metric names flagged** (rules): `up` 27, `node_cpu_seconds_total` 6, `http_requests_total` 4, `http_request_duration_seconds_bucket` 4, `container_cpu_usage_seconds_total` 3, `http_request_duration_seconds_count` 3, `container_memory_working_set_bytes` 2, `node_memory_MemTotal_bytes` 2, `node_filesystem_avail_bytes` 2, `node_boot_time_seconds` 2. 24 distinct names flagged in total.

**Top label renames** (rules): `job` -> `service.name` 170, `instance` -> `service.instance.id` or `host.name` 131, `pod` -> `k8s.pod.name` 37, `namespace` -> `k8s.namespace.name` 34, `server` -> `host.name` 11, `container` -> `k8s.container.name` 9, `cluster` -> `k8s.cluster.name` 8, `zone` -> `cloud.availability_zone` 6, `node` -> `k8s.node.name` or `host.name` 6, `service` -> `service.name` 4, `host` -> `host.name` 2, `env` 1, `version` 1. Some `server`, `cluster`, `node`, `zone` and `service` hits are exporter-specific labels, not resource attributes (see spot check).

## Findings

### 1. The biggest exposure is labels, not metric names: 1 in 4 rules depends on `job`, `instance` or a Kubernetes label

305 rules (24.7%) filter or group on a label key that OpenTelemetry treats as a resource attribute. `job` alone appears in 170 rules, and 66 rules select a specific `job` value. Under Prometheus's OTLP ingestion the `job` key survives but its value is built from `service.namespace/service.name`, so a hard-coded value can stop matching.

Example (`BlackboxProbeLowUptime`, blackbox exporter):

```promql
avg_over_time(probe_success{job="blackbox-exporter"}[30d]) * 100 < 99.9
```

If the probe data arrives with `job="monitoring/blackbox-exporter"`, the selector matches nothing and the rule never fires.

### 2. Kubernetes grouping keys collapse when attributes arrive under OTel names

`pod` (37 rules), `namespace` (34), `container` (9) and `cluster` (8) are used to group or filter. When Kubernetes metadata arrives as resource attributes (`k8s.pod.name`, stored as `k8s_pod_name` in Prometheus-style backends), `sum by (namespace, pod)` groups on labels that no longer exist and returns a single series.

Example (`KubernetesPodNotHealthy`, kube-state-metrics):

```promql
sum by (namespace, pod) (kube_pod_status_phase{phase=~"Pending|Unknown|Failed"}) > 0
```

It still fires, but the page no longer says which pod or namespace.

### 3. 13% of rules hide a unit conversion inside the query

163 rules (13.2%) carry a unit trap; 150 of the flags are a `* 100` that turns a 0-1 ratio into a percent before comparing it. That is fine while the query stays as written. It breaks when someone rewrites the rule on an OTel `*.utilization` metric (a 0-1 ratio), drops the `* 100` and keeps the threshold.

Example (`HostCpuStealNoisyNeighbor`, node_exporter):

```promql
avg without (cpu) (rate(node_cpu_seconds_total{mode="steal"}[5m])) * 100 > 10
```

On `system.cpu.utilization` the threshold is `0.1`. Left at `10`, the rule can never fire.

### 4. `up` is in 27 rules, and it fails in two opposite directions

`up` is created by the scraper. If you keep scraping (including with the OpenTelemetry Collector's Prometheus receiver), it stays. If services push OTLP instead, there is no `up` series at all.

- `up == 0` rules go silent. Example (`ClickhouseNodeDown`): `up{job="clickhouse"} == 0`.
- 12 rules wrap `up` in `absent()`, and those fire permanently. Example (`ThanosCompactIsDown`): `absent(up{job=~".*thanos-compact.*"} == 1)`.

Either way, the rule stops telling you whether the service is down.

### 5. A quarter of rules would go quiet, not error, if a name changes

314 rules (25.5%) are plain threshold checks that reference a name the tool expects to change and have no absence check. PromQL returns an empty result for a selector that matches nothing, and an empty result looks exactly like "healthy". Only 16 rules in the whole corpus use `absent()`, and 12 of those check `up`.

Example (`HostOutOfMemory`, node_exporter):

```promql
(node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes < .10)
```

Under the hostmetrics receiver this becomes `system.memory.usage` split by `state`. The old query returns nothing, so the alert stays quiet while the host runs out of memory.

### 6. The reasons behind thresholds are in comments, and comments don't survive the trip

1,191 rules (96.6%) compare against a number, and none records why in a machine-readable annotation. The corpus authors did write reasons: 356 rules (28.9%) have a YAML comment above them about the threshold, a default or tuning. Comments are dropped when rules are loaded into Prometheus, turned into a PrometheusRule object, or exported from the API, which is usually where a migration starts.

Example (`CortexAlertmanagerStateReplicationFailing`):

```yaml
# Threshold of 0.05/s avoids firing on transient single-event spikes.
- alert: CortexAlertmanagerStateReplicationFailing
  expr: 'rate(cortex_alertmanager_state_replication_failed_total[5m]) > 0.05'
```

Moving that sentence into an annotation (`threshold_reason`) is what keeps it attached to the rule.

### 7. The 4.9% metric-name figure is a floor: the tool's mapping table is small

Only 61 rules (4.9%) hit the tool's OTel metric table, because the table covers about 30 well-known patterns. 1,172 rules (95.1%) use metrics it doesn't know (database, broker and proxy exporters). That means "not checked", not "safe". Even among the 43 rules that use node_exporter metrics, only 18 were flagged.

Example (`HostOutOfInodes`, not flagged for its metric name):

```promql
(node_filesystem_files_free / node_filesystem_files < .10 and ON (instance, device, mountpoint) node_filesystem_readonly == 0) and node_filesystem_files > 0
```

The hostmetrics receiver reports inodes as `system.filesystem.inodes.usage`, so this rule needs a rewrite too. It also shows a tool bug: the upper-case `ON` hides the `instance` label from the label check (method.md, Tool issues).
