# Alert Archaeology Report

- **Generated:** 2026-12-02 14:35 UTC
- **Mode:** offline, from exported files
- **Alert definitions:** 1233 from 122 input file(s)
- **Stale after:** 730 days without modification
- **Tool:** alert-archaeology 0.1.0

> Built offline from exported files. The tool made no network calls and changed nothing in any monitoring system. Every flag and every keep/fix/drop suggestion is a heuristic starting point: confirm each one with the alert's owner.

## Summary

| Input | File | Alerts | Note |
|---|---|---|---|
| Prometheus rules | awesome-prometheus-alerts/dist/rules\apache\lusitaniae-apache-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\apache-flink\flink-prometheus-reporter.yml | 12 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\apache-spark\spark-prometheus.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\apc-ups\apcupsd_exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\argocd\embedded-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\aws-cloudwatch\prometheus-cloudwatch-exporter.yml | 13 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\azure\azure-metrics-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\blackbox\blackbox-exporter.yml | 10 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\caddy\embedded-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cassandra\criteo-cassandra-exporter.yml | 18 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cassandra\instaclustr-cassandra-exporter.yml | 12 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\ceph\embedded-exporter.yml | 26 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cert-manager\embedded-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cilium\embedded-exporter.yml | 31 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\clickhouse\embedded-exporter.yml | 23 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cloudflare\lablabs-cloudflare-exporter.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cloudnativepg\embedded-exporter.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cluster-autoscaler\embedded-exporter.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\consul\consul-exporter.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\coredns\embedded-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\cortex\embedded-exporter.yml | 23 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\couchdb\gesellix-couchdb-prometheus-exporter.yml | 24 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\digitalocean\digitalocean-exporter.yml | 11 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\docker-containers\google-cadvisor.yml | 10 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\ebpf\ebpf-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\elasticsearch\prometheus-community-elasticsearch-exporter.yml | 22 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\envoy\embedded-exporter.yml | 20 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\etcd\embedded-exporter.yml | 19 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\external-secrets-operator\embedded-exporter.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\fluxcd\embedded-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\freeswitch\znerol-freeswitch-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\gitlab-ci\gitaly.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\gitlab-ci\gitlab-built-in-exporter.yml | 23 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\gitlab-ci\workhorse.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\golang\golang-exporter.yml | 10 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\google-cloud-stackdriver\stackdriver-exporter.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\grafana-alloy\embedded-exporter.yml | 7 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\grafana-mimir\embedded-exporter.yml | 55 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\grafana-tempo\embedded-exporter.yml | 28 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\graph-node\embedded-exporter.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\hadoop\jmx_exporter.yml | 15 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\haproxy\embedded-exporter-v2.yml | 17 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\haproxy\haproxy-exporter-v1.yml | 16 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\hashicorp-vault\embedded-exporter.yml | 7 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\host-and-hardware\node-exporter.yml | 41 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\ipmi\ipmi-exporter.yml | 17 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\istio\embedded-exporter.yml | 11 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\jaeger\embedded-exporter-legacy.yml | 13 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\jaeger\embedded-exporter.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\jenkins\metric-plugin.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\juniper\czerwonk-junos-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\jvm\jvm-exporter.yml | 12 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\kafka\danielqsj-kafka-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\kafka\linkedin-kafka-exporter.yml | 2 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\karpenter\embedded-exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\keda\embedded-exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\keycloak\aerogear-keycloak-metrics-spi.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\kubernetes\kubestate-exporter.yml | 46 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\kyverno\embedded-exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\linkerd\embedded-exporter.yml | 1 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\litellm\embedded-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\loki\embedded-exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\longhorn\embedded-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\meilisearch\embedded-exporter.yml | 2 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\memcached\memcached-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\minio\embedded-exporter.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\mongodb\dcu-mongodb-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\mongodb\percona-mongodb-exporter.yml | 12 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\mongodb\stefanprodan-mgob-exporter.yml | 1 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\mysql\mysqld-exporter.yml | 18 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\nats\nats-exporter.yml | 13 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\netdata\embedded-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\nginx\knyar-nginx-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\nomad\embedded-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\nvidia-gpu\nvidia-dcgm-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\openebs\embedded-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\opensearch\opensearch-project-opensearch-prometheus-exporter.yml | 12 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\openstack\openstack-exporter.yml | 20 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\opentelemetry-collector\embedded-exporter.yml | 15 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\oracle-database\iamseth-oracledb-exporter.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\patroni\embedded-exporter-patroni.yml | 1 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\pgbouncer\spreaker-pgbouncer-exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\php-fpm\bakins-fpm-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\postgresql\postgres-exporter.yml | 25 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\process-exporter\process-exporter.yml | 10 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\prometheus-self-monitoring\embedded-exporter.yml | 36 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\promtail\embedded-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\proxmox-ve\prometheus-pve-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\pulsar\embedded-exporter.yml | 10 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\python\python-exporter.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\rabbitmq\kbudde-rabbitmq-exporter.yml | 11 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\rabbitmq\rabbitmq-exporter.yml | 14 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\redis\oliver006-redis-exporter.yml | 16 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\ruby\ruby-exporter.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\s.m.a.r.t-device-monitoring\smartctl-exporter.yml | 9 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\sidekiq\strech-sidekiq-exporter.yml | 2 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\sip-exporter\aibudaevv-sip-exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\snmp\snmp-exporter.yml | 7 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\solr\embedded-exporter.yml | 10 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\speedtest\nlamirault-speedtest-exporter.yml | 2 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\spinnaker\embedded-exporter.yml | 12 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\sql-server\ozarklake-mssql-exporter.yml | 2 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\ssl\tls\ribbybibby-ssl-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\systemd\systemd-exporter.yml | 7 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-bucket-replicate.yml | 2 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-compactor.yml | 5 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-component-absent.yml | 7 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-query.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-receiver.yml | 10 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-ruler.yml | 11 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-sidecar.yml | 2 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\thanos\thanos-store.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\traefik\embedded-exporter-v1.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\traefik\embedded-exporter-v2.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\velero\embedded-exporter.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\vllm\embedded-exporter.yml | 6 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\vmware\pryorda-vmware-exporter.yml | 4 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\windows-server\windows-exporter.yml | 8 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\wireguard\mindflavor-prometheus-wireguard-exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\zfs\node-exporter.yml | 1 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\zfs\zfs_exporter.yml | 3 | - |
| Prometheus rules | awesome-prometheus-alerts/dist/rules\zookeeper\dabealu-zookeeper-exporter.yml | 4 | - |

Some files could not be used. See [Files not read](#files-not-read).

**Severity (normalised):** critical 470, medium 726, info 37

**Suggested (heuristic):** keep 0, fix 1220, drop 13

| Flag | Tag | Alerts | Risk | Why it matters |
|---|---|---|---|---|
| No owner or route | no-owner | 1233 | lost | Nobody is clearly responsible. Either it notifies no one, or only a catch-all route sees it, and nobody can say whether it is still needed. |
| Vendor-specific metric names | otel-metric | 61 | breaks | These names change under OpenTelemetry semantic conventions (and often the attributes and units change with them). A rule copied as-is queries a series that no longer exists. |
| Label keys that typically get renamed | labels | 305 | breaks | Filters and groupings on these keys match nothing once resource attributes follow OTel naming. Check how your backend translates them. |
| Unit-sensitive threshold | unit | 163 | breaks | The number is only right in the unit it was written for. OTel uses seconds, bytes and 0-1 ratios; legacy tools often use milliseconds, megabytes and percent. |
| No-data handling | no-data | 330 | breaks | What happens when the data stops is exactly what changes during a migration: renamed metrics look like missing data. |
| Time window, schedule or suppression logic | schedule | 0 | lost | Business hours, mute timings and suppression rules live outside the query and are easy to drop. Each one encodes a decision that needs recording and rebuilding. |
| Non-default (magic) threshold | magic | 14 | lost | Somebody chose this number for a reason, often after an incident. Ask the owner why, and write the reason down before it is reset to a default. |
| Duplicate or near-duplicate query | duplicate | 277 | clean-up | Same or almost the same condition defined more than once. Migrate one and retire the rest, or merge them deliberately. |
| Very old or never modified | stale | 0 | clean-up | Untouched for years. It may still be right, or it may watch something that no longer exists. Ask. |
| Disabled, paused or muted | disabled | 0 | clean-up | Not active today. Migrating it adds noise; dropping it is usually right, but confirm first. |

Risk: **breaks** = a copied rule stops working or fires wrongly; **lost** = knowledge that disappears unless someone writes it down; **clean-up** = noise to retire rather than migrate.

## Prove these first

The 10 most critical alerts, ranked by severity and then by how directly the route reaches a person (pager first). Test each one end to end during the parallel run, before the old platform is switched off. Alerts suggested for drop are left out.

| # | Alert | Source | Severity | Route | Before you test | How to prove it |
|---|---|---|---|---|---|---|
| 1 | ApacheDown | Prometheus | critical | (none) | fix first: no-owner | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 2 | ApcUpsBatteryNearlyEmpty | Prometheus | critical | (none) | fix first: no-owner | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 3 | ApcUpsLessThan15MinutesOfBatteryTimeRemaining | Prometheus | critical | (none) | fix first: no-owner | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 4 | AwsAlbHigh5xxErrorRate | Prometheus | critical | (none) | fix first: no-owner, unit | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 5 | AwsAlbUnhealthyTargets | Prometheus | critical | (none) | fix first: no-owner | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 6 | BlackboxProbeFailed | Prometheus | critical | (none) | fix first: no-owner | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 7 | BlackboxProbeHttpFailure | Prometheus | critical | (none) | fix first: no-owner | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 8 | BlackboxSslCertificateExpired | Prometheus | critical | (none) | fix first: no-owner, duplicate | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 9 | BlackboxSslCertificateWillExpireVerySoon | Prometheus | critical | (none) | fix first: no-owner, duplicate | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |
| 10 | CaddyHighHttp4xxErrorRateService | Prometheus | critical | (none) | fix first: no-owner, labels, unit, no-data, duplicate | Assign an owner and a route first, then trigger it in the parallel run and confirm a person is paged |

## Inventory

One row per alert definition. **Suggested** is a heuristic, not a decision; **Owner to confirm** is the best guess at who should make that decision. Flag tags are explained in the summary table.

| # | Alert | Source | Severity | Owner / route | Threshold | Metrics | Label keys | Flags | Suggested (heuristic) | Owner to confirm |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ApacheDown | Prometheus | critical | none | == 0 | apache_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 2 | ApacheWorkersLoad | Prometheus | medium | none | > 80 | apache_workers, apache_scoreboard | state, instance | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 3 | ApacheResponseTimeTooHigh | Prometheus | medium | none | > 5000 | apache_duration_ms_total, apache_accesses_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 4 | ApacheRestart | Prometheus | info | none | < 1 | apache_uptime_seconds_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 5 | FlinkJobIsNotRunning | Prometheus | critical | none | == 0 | flink_jobmanager_numRunningJobs | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 6 | FlinkTaskmanagerHeapMemoryHigh | Prometheus | medium | none | > 0.9 | flink_taskmanager_Status_JVM_Memory_Heap_Used, flink_taskmanager_Status_JVM_Memory_Heap_Max | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 7 | FlinkJobmanagerHeapMemoryHigh | Prometheus | medium | none | > 0.9 | flink_jobmanager_Status_JVM_Memory_Heap_Used, flink_jobmanager_Status_JVM_Memory_Heap_Max | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 8 | FlinkNoTaskmanagersRegistered | Prometheus | critical | none | == 0 | flink_jobmanager_numRegisteredTaskManagers | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 9 | FlinkAllTaskSlotsUsed | Prometheus | medium | none | == 0 | flink_jobmanager_taskSlotsAvailable | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 10 | FlinkJobRestartIncreasing | Prometheus | medium | none | > 1 | flink_jobmanager_job_numRestarts | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 11 | FlinkCheckpointFailures | Prometheus | medium | none | > 1 | flink_jobmanager_job_numberOfFailedCheckpoints | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 12 | FlinkCheckpointDurationHigh | Prometheus | medium | none | > 60 | flink_jobmanager_job_lastCheckpointDuration | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 13 | FlinkTaskBackpressured | Prometheus | medium | none | == 1 | flink_taskmanager_job_task_isBackPressured | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 14 | FlinkTaskHighBackpressureTime | Prometheus | medium | none | > 500 | flink_taskmanager_job_task_backPressuredTimeMsPerSecond | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 15 | FlinkTaskmanagerGcTimeHigh | Prometheus | medium | none | > 100 | flink_taskmanager_Status_JVM_GarbageCollector_All_Time | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 16 | FlinkNoRecordsProcessed | Prometheus | medium | none | == 0 | flink_taskmanager_job_task_numRecordsIn | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 17 | SparkWorkerMemoryExhausted | Prometheus | medium | none | == 0 | metrics_worker_memFree_MB_Value | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 18 | SparkExecutorHighDiskSpill | Prometheus | medium | none | > 1e9 | metrics_executor_diskUsed_bytes | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 19 | SparkNoAliveWorkers | Prometheus | critical | none | == 0 | metrics_master_aliveWorkers_Value | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 20 | SparkExecutorAllTasksFailing | Prometheus | critical | none | > 0 | metrics_executor_failedTasks_total, metrics_executor_completedTasks_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 21 | SparkTooManyWaitingApps | Prometheus | medium | none | > 10 | metrics_master_waitingApps_Value | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 22 | SparkWorkerCoresExhausted | Prometheus | medium | none | == 0 | metrics_worker_coresFree_Value | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 23 | SparkExecutorHighGcTime | Prometheus | medium | none | > 0.1 | metrics_executor_totalGCTime_seconds_total, metrics_executor_totalDuration_seconds_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 24 | SparkExecutorHighTaskFailureRate | Prometheus | medium | none | > 0.1 | metrics_executor_failedTasks_total, metrics_executor_totalTasks_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 25 | ApcUpsLowBatteryVoltage | Prometheus | medium | none | < 0.95 | apcupsd_battery_volts, apcupsd_battery_nominal_volts | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 26 | ApcUpsHighTemperature | Prometheus | medium | none | >= 40 | apcupsd_internal_temperature_celsius | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 27 | ApcUpsBatteryNearlyEmpty | Prometheus | critical | none | < 10 | apcupsd_battery_charge_percent | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 28 | ApcUpsLessThan15MinutesOfBatteryTimeRemaining | Prometheus | critical | none | < 900 | apcupsd_battery_time_left_seconds | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 29 | ApcUpsAcInputOutage | Prometheus | medium | none | > 0 | apcupsd_battery_time_on_seconds | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 30 | ApcUpsHighLoad | Prometheus | medium | none | > 80 | apcupsd_ups_load_percent | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 31 | ArgocdServiceNotSynced | Prometheus | medium | none | != 0 | argocd_app_info | sync_status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 32 | ArgocdServiceUnhealthy | Prometheus | medium | none | != 0 | argocd_app_info | health_status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 33 | ArgocdApplicationSyncFailed | Prometheus | medium | none | > 0 | argocd_app_sync_total | phase, name, project | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 34 | ArgocdClusterConnectionError | Prometheus | medium | none | < 1 | argocd_cluster_connection_status | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 35 | ArgocdGitFetchFailures | Prometheus | medium | none | > 0 | argocd_git_fetch_fail_total | repo | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 36 | ArgocdHighGrpcErrorRate | Prometheus | medium | none | > 5 | grpc_server_handled_total | grpc_code | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 37 | ArgocdRepoServerTooManyPendingRequests | Prometheus | medium | none | > 50 | argocd_repo_pending_request_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 38 | ArgocdRepoServerSlowGitOperations | Prometheus | medium | none | > 30 | argocd_git_request_duration_seconds_bucket | le, repo | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 39 | ArgocdApplicationControllerSlowReconciliation | Prometheus | medium | none | > 60 | argocd_app_reconcile_bucket | le | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 40 | AwsEc2HighCpuUtilization | Prometheus | medium | none | > 90 | aws_ec2_cpuutilization_average | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 41 | AwsRdsHighCpuUtilization | Prometheus | medium | none | > 90 | aws_rds_cpuutilization_average | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 42 | AwsRdsLowFreeStorageSpace | Prometheus | medium | none | < 2000000000 | aws_rds_free_storage_space_average | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 43 | AwsRdsHighDatabaseConnections | Prometheus | medium | none | > 100 | aws_rds_database_connections_average | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 44 | AwsAlbUnhealthyTargets | Prometheus | critical | none | > 0 | aws_applicationelb_unhealthy_host_count_average | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 45 | AwsAlbHigh5xxErrorRate | Prometheus | critical | none | > 5 | aws_applicationelb_httpcode_elb_5_xx_count_sum, aws_applicationelb_request_count_sum | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 46 | CloudwatchExporterScrapeError | Prometheus | medium | none | > 0 | cloudwatch_exporter_scrape_error | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 47 | CloudwatchExporterSlowScrape | Prometheus | medium | none | > 300 | cloudwatch_exporter_scrape_duration_seconds | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 48 | CloudwatchApiHighRequestRate | Prometheus | medium | none | > 100 | cloudwatch_requests_total | instance, namespace | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 49 | AwsSqsQueueMessagesVisible | Prometheus | medium | none | > 1000 | aws_sqs_approximate_number_of_messages_visible_average | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 50 | AwsSqsMessageAgeTooOld | Prometheus | medium | none | > 3600 | aws_sqs_approximate_age_of_oldest_message_maximum | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 51 | AwsAlbHighTargetResponseTime | Prometheus | medium | none | > 2 | aws_applicationelb_target_response_time_average | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 52 | AwsLambdaHighErrorRate | Prometheus | medium | none | > 5 | aws_lambda_errors_sum, aws_lambda_invocations_sum | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 53 | AzureApiReadRateLimitApproaching | Prometheus | medium | none | < 100 | azurerm_api_ratelimit | type | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 54 | AzureApiWriteRateLimitApproaching | Prometheus | medium | none | < 50 | azurerm_api_ratelimit | type | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 55 | AzureExporterSlowCollection | Prometheus | medium | none | > 300 | azurerm_stats_metric_collecttime_sum, azurerm_stats_metric_collecttime_count | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 56 | BlackboxProbeFailed | Prometheus | critical | none | == 0 | probe_success | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 57 | BlackboxProbeHttpFailure | Prometheus | critical | none | <= 199 | probe_http_status_code | - | no-owner, magic | fix: assign an owner and route | UNASSIGNED: find an owner |
| 58 | BlackboxProbeLowUptime | Prometheus | info | none | < 99.9 | probe_success | job | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 59 | BlackboxSlowProbe | Prometheus | medium | none | > 1 | probe_duration_seconds | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 60 | BlackboxProbeSlowHttp | Prometheus | medium | none | > 1 | probe_http_duration_seconds | instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 61 | BlackboxProbeSlowPing | Prometheus | medium | none | > 1 | probe_icmp_duration_seconds | instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 62 | BlackboxSslCertificateWillExpireVerySoon | Prometheus | critical | none | < 3 | probe_ssl_earliest_cert_expiry | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 63 | BlackboxSslCertificateExpired | Prometheus | critical | none | < 0 | probe_ssl_earliest_cert_expiry | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 64 | BlackboxConfigurationReloadFailure | Prometheus | medium | none | != 1 | blackbox_exporter_config_last_reload_successful | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 65 | BlackboxSslCertificateWillExpireSoon | Prometheus | medium | none | < 20 | probe_ssl_earliest_cert_expiry | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 66 | CaddyReverseProxyDown | Prometheus | critical | none | == 0 | caddy_reverse_proxy_upstreams_healthy | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 67 | CaddyHighHttp4xxErrorRateService | Prometheus | critical | none | > 5 | caddy_http_request_duration_seconds_count | code, instance | no-owner, labels, unit, no-data, duplicate | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 68 | CaddyHighHttp5xxErrorRateService | Prometheus | critical | none | > 5 | caddy_http_request_duration_seconds_count | code, instance | no-owner, labels, unit, no-data, duplicate | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 69 | CassandraHintsCount | Prometheus | critical | none | > 3 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 70 | CassandraNodeDown | Prometheus | critical | none | > 0 | cassandra_stats | name, service, group, cluster, env | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 71 | CassandraConnectionTimeoutsTotal(criteo) | Prometheus | critical | none | > 5 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 72 | CassandraStorageExceptions(criteo) | Prometheus | critical | none | > 1 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 73 | CassandraTombstoneDump(criteo) | Prometheus | critical | none | > 1000 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 74 | CassandraClientRequestUnavailableWrite(criteo) | Prometheus | critical | none | > 0 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 75 | CassandraClientRequestUnavailableRead(criteo) | Prometheus | critical | none | > 0 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 76 | CassandraClientRequestWriteFailure(criteo) | Prometheus | critical | none | > 0.05 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 77 | CassandraClientRequestReadFailure(criteo) | Prometheus | critical | none | > 0.05 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 78 | CassandraCompactionTaskPending | Prometheus | medium | none | > 100 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 79 | CassandraViewwriteLatency | Prometheus | medium | none | > 100000 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 80 | CassandraCommitlogPendingTasks(criteo) | Prometheus | medium | none | > 15 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 81 | CassandraCompactionExecutorBlockedTasks(criteo) | Prometheus | medium | none | > 0 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 82 | CassandraFlushWriterBlockedTasks(criteo) | Prometheus | medium | none | > 0 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 83 | CassandraRepairPendingTasks | Prometheus | medium | none | > 2 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 84 | CassandraRepairBlockedTasks | Prometheus | medium | none | > 0 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 85 | CassandraCacheHitRateKeyCache | Prometheus | medium | none | < .85 | cassandra_stats | name | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 86 | CassandraAuthenticationFailures | Prometheus | medium | none | > 5 | cassandra_stats | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 87 | CassandraNodeIsUnavailable | Prometheus | critical | none | < 1 | cassandra_endpoint_active | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 88 | CassandraConnectionTimeoutsTotal(instaclustr) | Prometheus | critical | none | > 5 | cassandra_client_request_timeouts_total | cassandra_cluster, instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 89 | CassandraStorageExceptions(instaclustr) | Prometheus | critical | none | > 1 | cassandra_storage_exceptions_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 90 | CassandraTombstoneDump(instaclustr) | Prometheus | critical | none | > 100 | cassandra_table_tombstones_scanned | quantile, instance, cassandra_cluster, keyspace | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 91 | CassandraClientRequestUnavailableWrite(instaclustr) | Prometheus | critical | none | > 0 | cassandra_client_request_unavailable_exceptions_total | operation | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 92 | CassandraClientRequestUnavailableRead(instaclustr) | Prometheus | critical | none | > 0 | cassandra_client_request_unavailable_exceptions_total | operation | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 93 | CassandraClientRequestWriteFailure(instaclustr) | Prometheus | critical | none | > 5 | cassandra_client_request_failures_total | operation | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 94 | CassandraClientRequestReadFailure(instaclustr) | Prometheus | critical | none | > 5 | cassandra_client_request_failures_total | operation | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 95 | CassandraManyCompactionTasksArePending | Prometheus | medium | none | > 100 | cassandra_table_estimated_pending_compactions | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 96 | CassandraCommitlogPendingTasks(instaclustr) | Prometheus | medium | none | > 15 | cassandra_commit_log_pending_tasks | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 97 | CassandraCompactionExecutorBlockedTasks(instaclustr) | Prometheus | medium | none | > 15 | cassandra_thread_pool_blocked_tasks | pool | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 98 | CassandraFlushWriterBlockedTasks(instaclustr) | Prometheus | medium | none | > 15 | cassandra_thread_pool_blocked_tasks | pool | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 99 | CephOsdDown(>=10%) | Prometheus | critical | none | >= 10 | ceph_osd_up | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 100 | CephPgDown | Prometheus | critical | none | > 0 | ceph_pg_down | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 101 | CephMonitorQuorumAtRisk | Prometheus | critical | none | == 1 | ceph_health_detail, ceph_mon_quorum_status, ceph_mon_metadata | name | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 102 | CephOsdDown | Prometheus | medium | none | == 0 | ceph_osd_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 103 | CephMonitorDown | Prometheus | medium | none | == 0 | ceph_mon_quorum_status, ceph_mon_metadata | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 104 | CephMonitorLowSpace | Prometheus | medium | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 105 | CephOsdNearFull | Prometheus | medium | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 106 | CephOsdReweighted | Prometheus | medium | none | < 1 | ceph_osd_weight | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 107 | CephPgBackfillFull | Prometheus | medium | none | > 0 | ceph_pg_backfill_toofull | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 108 | CephMonitorClockSkew | Prometheus | medium | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 109 | CephHealthError | Prometheus | critical | none | == 2 | ceph_health_status | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 110 | CephPgIncomplete | Prometheus | critical | none | > 0 | ceph_pg_incomplete | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 111 | CephPgUnavailable | Prometheus | critical | none | > 0 | ceph_pg_total, ceph_pg_active | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 112 | CephOsdFull | Prometheus | critical | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 113 | CephDaemonCrashDetected | Prometheus | critical | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 114 | CephMdsUnhealthy | Prometheus | critical | none | == 1 | ceph_health_detail | name | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 115 | CephHealthWarning | Prometheus | medium | none | == 1 | ceph_health_status | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 116 | CephHighOsdLatency | Prometheus | medium | none | > 5000 | ceph_osd_apply_latency_ms | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 117 | CephPgInconsistent | Prometheus | medium | none | > 0 | ceph_pg_inconsistent | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 118 | CephPgActivationLong | Prometheus | medium | none | > 0 | ceph_pg_activating | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 119 | CephPoolNearFull | Prometheus | medium | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 120 | CephPoolBackfillFull | Prometheus | medium | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 121 | CephPgNotScrubbed | Prometheus | medium | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 122 | CephPgNotDeepScrubbed | Prometheus | medium | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 123 | CephSlowOps | Prometheus | medium | none | > 0 | ceph_healthcheck_slow_ops | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 124 | CephPoolFull | Prometheus | critical | none | == 1 | ceph_health_detail | name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 125 | Cert-managerAbsent | Prometheus | critical | none | - | up | job | no-owner, otel-metric, labels, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rename label keys; merge with its near-duplicate | UNASSIGNED: find an owner |
| 126 | Cert-managerCertificateNotReady | Prometheus | critical | none | == 1 | certmanager_certificate_ready_status | condition, name, exported_namespace, namespace | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 127 | Cert-managerHittingAcmeRateLimits | Prometheus | critical | none | > 0 | certmanager_acme_client_request_count | status, host | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 128 | Cert-managerCertificateExpiringSoon | Prometheus | medium | none | - | certmanager_certificate_expiration_timestamp_seconds | exported_namespace, namespace, name | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 129 | CiliumAgentUnreachableNodes | Prometheus | medium | none | > 0 | cilium_unreachable_nodes | pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 130 | CiliumAgentUnreachableHealthEndpoints | Prometheus | medium | none | > 0 | cilium_unreachable_health_endpoints | pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 131 | CiliumOperatorExhaustedIpamIps | Prometheus | critical | none | <= 0 | cilium_operator_ipam_ips | type | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 132 | CiliumAgentHighDeniedRate | Prometheus | info | none | > 0 | cilium_drop_count_total | reason, pod | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 133 | CiliumAgentConntrackTableFull | Prometheus | critical | none | > 0 | cilium_drop_count_total | reason, pod | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 134 | CiliumAgentNatTableFull | Prometheus | critical | none | > 0 | cilium_drop_count_total | reason, pod | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 135 | CiliumClustermeshRemoteClusterNotReady | Prometheus | critical | none | > 0 | cilium_clustermesh_remote_cluster_readiness_status | source_cluster, target_cluster | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 136 | CiliumClustermeshRemoteClusterFailing | Prometheus | critical | none | > 0 | cilium_clustermesh_remote_cluster_failures | source_cluster, target_cluster | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 137 | CiliumKvstoremeshRemoteClusterNotReady | Prometheus | critical | none | > 0 | cilium_kvstoremesh_remote_cluster_readiness_status | source_cluster, target_cluster | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 138 | CiliumKvstoremeshRemoteClusterFailing | Prometheus | critical | none | > 0 | cilium_kvstoremesh_remote_cluster_failures | source_cluster, target_cluster | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 139 | CiliumKvstoremeshSyncErrors | Prometheus | critical | none | > 0.05 | cilium_kvstoremesh_kvstore_sync_errors_total | source_cluster | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 140 | CiliumAgentFailingControllers | Prometheus | medium | none | > 0 | cilium_controllers_failing | pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 141 | CiliumAgentEndpointFailures | Prometheus | medium | none | > 0 | cilium_endpoint_state | endpoint_state, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 142 | CiliumAgentEndpointRegenerationFailures | Prometheus | medium | none | > 0.05 | cilium_endpoint_regenerations_total | outcome, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 143 | CiliumAgentEndpointUpdateFailure | Prometheus | medium | none | > 0.05 | cilium_k8s_client_api_calls_total | method, endpoint, return_code, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 144 | CiliumAgentMapOperationFailures | Prometheus | medium | none | > 0.05 | cilium_bpf_map_ops_total | outcome, map_name, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 145 | CiliumAgentBpfMapPressure | Prometheus | medium | none | > 0.9 | cilium_bpf_map_pressure | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 146 | CiliumAgentConntrackFailedGarbageCollection | Prometheus | medium | none | > 0.05 | cilium_datapath_conntrack_gc_runs_total | status, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 147 | CiliumAgentHighDropRate | Prometheus | medium | none | > 0.05 | cilium_drop_count_total | reason, pod | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 148 | CiliumAgentPolicyMapPressure | Prometheus | medium | none | > 0.9 | cilium_bpf_map_pressure | map_name, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 149 | CiliumAgentPolicyImportErrors | Prometheus | medium | none | > 0.05 | cilium_policy_change_total | outcome, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 150 | CiliumAgentPolicyImplementationDelay | Prometheus | medium | none | > 60 | cilium_policy_implementation_delay_bucket | le, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 151 | CiliumNode-localHighIdentityAllocation | Prometheus | medium | none | > 0.8 | cilium_identity | type, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 152 | CiliumClusterHighIdentityAllocation | Prometheus | medium | none | > 0.8 | cilium_identity | type | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 153 | CiliumOperatorLowAvailableIpamIps | Prometheus | medium | none | > 0.9 | cilium_operator_ipam_ips | type | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 154 | CiliumOperatorIpamInterfaceCreationRateHigh | Prometheus | medium | none | > 0.05 | cilium_operator_ipam_interface_creation_ops | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 155 | CiliumAgentApiErrors | Prometheus | medium | none | > 0.05 | cilium_agent_api_process_time_seconds_count | return_code, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 156 | CiliumHubbleLostEvents | Prometheus | medium | none | > 0.05 | hubble_lost_events_total | pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 157 | CiliumHubbleHighDnsErrorRate | Prometheus | medium | none | > 0.1 | hubble_dns_responses_total | rcode, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 158 | CiliumAgentEndpointCreateFailure | Prometheus | info | none | > 0.05 | cilium_api_limiter_processed_requests_total | api_call, outcome, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 159 | CiliumAgentKubernetesClientErrors | Prometheus | info | none | > 0.05 | cilium_k8s_client_api_calls_total | endpoint, return_code, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 160 | ClickhouseNodeDown | Prometheus | critical | none | == 0 | up | job | no-owner, otel-metric, labels, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 161 | ClickhouseNoAvailableReplicas | Prometheus | critical | none | > 0 | ClickHouseErrorMetric_NO_AVAILABLE_REPLICA | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 162 | ClickhouseNoLiveReplicas | Prometheus | critical | none | > 0 | ClickHouseErrorMetric_TOO_FEW_LIVE_REPLICAS | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 163 | ClickhouseInterserverConnectionIssues | Prometheus | medium | none | > 50 | ClickHouseMetrics_InterserverConnection | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 164 | ClickhouseZookeeperConnectionIssues | Prometheus | medium | none | != 1 | ClickHouseMetrics_ZooKeeperSession | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 165 | ClickhouseMemoryUsageCritical | Prometheus | critical | none | > 90 | ClickHouseAsyncMetrics_CGroupMemoryUsed, ClickHouseAsyncMetrics_CGroupMemoryTotal | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 166 | ClickhouseMemoryUsageWarning | Prometheus | medium | none | > 80 | ClickHouseAsyncMetrics_CGroupMemoryUsed, ClickHouseAsyncMetrics_CGroupMemoryTotal | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 167 | ClickhouseDiskSpaceCriticalOnDefault | Prometheus | critical | none | < 10 | ClickHouseAsyncMetrics_DiskAvailable_default, ClickHouseAsyncMetrics_DiskUsed_default | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 168 | ClickhouseDiskSpaceLowOnDefault | Prometheus | medium | none | < 20 | ClickHouseAsyncMetrics_DiskAvailable_default, ClickHouseAsyncMetrics_DiskUsed_default | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 169 | ClickhouseTooManyPartsPerPartition | Prometheus | medium | none | > 100 | ClickHouseAsyncMetrics_MaxPartCountForPartition | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 170 | ClickhouseHighNetworkUsage | Prometheus | medium | none | > 100 | ClickHouseProfileEvents_NetworkSendBytes, ClickHouseProfileEvents_NetworkReceiveBytes | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 171 | ClickhouseHighTcpConnections | Prometheus | medium | none | > 400 | ClickHouseMetrics_TCPConnection | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 172 | ClickhouseReplicaErrors | Prometheus | critical | none | > 0 | ClickHouseErrorMetric_ALL_REPLICAS_ARE_STALE, ClickHouseErrorMetric_ALL_REPLICAS_LOST | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 173 | ClickhouseReadonlyReplica | Prometheus | critical | none | > 0 | ClickHouseMetrics_ReadonlyReplica | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 174 | ClickhouseReplicatedDataLoss | Prometheus | critical | none | > 0 | ClickHouseProfileEvents_ReplicatedDataLoss | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 175 | ClickhouseZookeeperHardwareException | Prometheus | critical | none | > 0 | ClickHouseProfileEvents_ZooKeeperHardwareExceptions | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 176 | ClickhouseDistributedRejectedInserts | Prometheus | critical | none | > 3 | ClickHouseProfileEvents_DistributedRejectedInserts | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 177 | ClickhouseReplicationLag | Prometheus | medium | none | > 300 | ClickHouseAsyncMetrics_ReplicasMaxAbsoluteDelay | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 178 | ClickhouseRejectedInsertQueries | Prometheus | medium | none | > 2 | ClickHouseProfileEvents_RejectedInserts | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 179 | ClickhouseDelayedInsertQueries | Prometheus | medium | none | > 10 | ClickHouseProfileEvents_DelayedInserts | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 180 | ClickhouseDiskSpaceLowOnBackups | Prometheus | medium | none | < 20 | ClickHouseAsyncMetrics_DiskAvailable_backups, ClickHouseAsyncMetrics_DiskUsed_backups | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 181 | ClickhouseAuthenticationFailures | Prometheus | info | none | > 3 | ClickHouseErrorMetric_AUTHENTICATION_FAILED | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 182 | ClickhouseAccessDeniedErrors | Prometheus | info | none | > 3 | ClickHouseErrorMetric_RESOURCE_ACCESS_DENIED | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 183 | CloudflareLoadBalancerPoolUnhealthy | Prometheus | critical | none | == 0 | cloudflare_zone_pool_health_status | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 184 | CloudflareHttp5xxErrorRate | Prometheus | critical | none | > 5 | cloudflare_zone_requests_status | status, zone | no-owner, labels, unit, no-data, duplicate | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 185 | CloudflareHttp4xxErrorRate | Prometheus | medium | none | > 5 | cloudflare_zone_requests_status | status, zone | no-owner, labels, unit, no-data, duplicate | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 186 | CloudflareHighThreatCount | Prometheus | medium | none | > 3 | cloudflare_zone_threats_total | zone | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 187 | CloudflareHighRequestRate | Prometheus | medium | none | > 150 | cloudflare_zone_requests_total | zone | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 188 | CloudnativepgInstanceDown | Prometheus | critical | none | == 0 | cnpg_collector_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 189 | CloudnativepgReplicaNotStreaming | Prometheus | critical | none | == 1 | cnpg_pg_replication_in_recovery, cnpg_pg_replication_is_wal_receiver_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 190 | CloudnativepgReplicationLag(>5m) | Prometheus | medium | none | > 300 | cnpg_pg_replication_lag | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 191 | CloudnativepgInactiveReplicationSlot | Prometheus | medium | none | == 0 | cnpg_pg_replication_slots_pg_wal_lsn_diff, cnpg_pg_replication_slots_active | instance, slot_name | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 192 | CloudnativepgWalArchivingFailing | Prometheus | critical | none | - | cnpg_pg_stat_archiver_last_failed_time, cnpg_pg_stat_archiver_last_archived_time | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 193 | CloudnativepgWalSegmentsWaitingForArchive(>10) | Prometheus | medium | none | > 10 | cnpg_collector_pg_wal_archive_status | value | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 194 | CloudnativepgInstanceFenced | Prometheus | info | none | == 1 | cnpg_collector_fencing_on | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 195 | CloudnativepgMetricsCollectionErrors | Prometheus | info | none | == 1 | cnpg_collector_last_collection_error | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 196 | ClusterAutoscalerMainLoopStalled | Prometheus | critical | none | > 300 | cluster_autoscaler_last_activity | activity | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 197 | ClusterAutoscalerClusterNotSafeToAutoscale | Prometheus | critical | none | == 0 | cluster_autoscaler_cluster_safe_to_autoscale | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 198 | ClusterAutoscalerNodeCountNearMaximum(>80%) | Prometheus | medium | none | > 80 | cluster_autoscaler_nodes_count, cluster_autoscaler_max_nodes_count | state | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 199 | ClusterAutoscalerNodeGroupAtMaximumSize | Prometheus | medium | none | - | cluster_autoscaler_node_group_target_count, cluster_autoscaler_node_group_max_count | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 200 | ClusterAutoscalerNodeGroupUnhealthy | Prometheus | medium | none | == 0 | cluster_autoscaler_node_group_healthiness | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 201 | ClusterAutoscalerUnschedulablePods | Prometheus | medium | none | > 0 | cluster_autoscaler_unschedulable_pods_count | type | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 202 | ClusterAutoscalerFailedScale-up | Prometheus | medium | none | > 0 | cluster_autoscaler_failed_scale_ups_total | reason | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 203 | ClusterAutoscalerErrors | Prometheus | medium | none | > 3 | cluster_autoscaler_errors_total | type | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 204 | ConsulMissingMasterNode | Prometheus | critical | none | < 3 | consul_raft_peers | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 205 | ConsulAgentUnhealthy | Prometheus | critical | none | == 1 | consul_health_node_status | status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 206 | ConsulServiceHealthcheckFailed | Prometheus | critical | none | == 0 | consul_catalog_service_node_healthy | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 207 | ConsulHasNoRaftLeader | Prometheus | critical | none | != 1 | consul_raft_leader | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 208 | ConsulExporterQueryFailure | Prometheus | critical | none | != 1 | consul_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 209 | CorednsForwardPluginServfailRateCritical | Prometheus | critical | none | > 0.03 | coredns_forward_responses_total | rcode, pod, instance | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 210 | CorednsPanicCount | Prometheus | critical | none | > 0 | coredns_panics_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 211 | CorednsHighQueryLatency | Prometheus | critical | none | > 4 | coredns_dns_request_duration_seconds_bucket | instance, pod | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 212 | CorednsServfailErrorRateCritical | Prometheus | critical | none | > 0.03 | coredns_dns_responses_total | rcode, pod, instance, server, zone +2 more | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 213 | CorednsForwardPluginHighLatency | Prometheus | critical | none | > 4 | coredns_forward_request_duration_seconds_bucket | pod, instance, rcode | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 214 | CorednsForwardAllUpstreamsBroken | Prometheus | critical | none | > 0 | coredns_forward_healthcheck_broken_total | pod, instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 215 | CorednsServfailErrorRateHigh | Prometheus | medium | none | > 0.01 | coredns_dns_responses_total | rcode, pod, instance, server, zone +2 more | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 216 | CorednsForwardPluginServfailRateHigh | Prometheus | medium | none | > 0.01 | coredns_forward_responses_total | rcode, pod, instance | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 217 | CorednsForwardUpstreamHealthcheckFailing | Prometheus | medium | none | > 0 | coredns_forward_healthcheck_failures_total | pod, instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 218 | CortexNotConnectedToAlertmanager | Prometheus | critical | none | < 1 | cortex_prometheus_notifications_alertmanagers_discovered | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 219 | CortexAlertmanagerStateReplicationFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_state_replication_failed_total | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 220 | CortexRulerMissedEvaluations | Prometheus | medium | none | > 1 | cortex_prometheus_rule_group_iterations_missed_total, cortex_prometheus_rule_group_iterations_total | instance, rule_group | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 221 | CortexCompactorHasNotUploadedBlocks | Prometheus | critical | none | > 86400 | thanos_objstore_bucket_last_successful_upload_time | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 222 | CortexNotificationsAreBeingDropped | Prometheus | critical | none | > 0.05 | cortex_prometheus_notifications_dropped_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 223 | CortexNotificationErrors | Prometheus | critical | none | > 0.05 | cortex_prometheus_notifications_errors_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 224 | CortexIngesterUnhealthy | Prometheus | critical | none | > 0 | cortex_ring_members | state, name | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 225 | CortexFrontendQueriesStuck | Prometheus | critical | none | > 1 | cortex_query_frontend_queue_length | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 226 | CortexRequestErrors | Prometheus | critical | none | > 1 | cortex_request_duration_seconds_count | status_code, route, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 227 | CortexKvStoreFailure | Prometheus | critical | none | == 1 | cortex_kv_request_duration_seconds_count | status_code, pod, kv_name | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 228 | CortexQuery-schedulerQueriesStuck | Prometheus | critical | none | > 0 | cortex_query_scheduler_queue_length | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 229 | CortexIngesterHasNotShippedBlocks | Prometheus | critical | none | > 14400 | thanos_objstore_bucket_last_successful_upload_time, cortex_ingester_ingested_samples_total | job, instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 230 | CortexIngesterTsdbWalCorrupted | Prometheus | critical | none | > 0 | cortex_ingester_tsdb_wal_corruptions_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 231 | CortexIngesterTsdbWalWritesFailing | Prometheus | critical | none | > 0.05 | cortex_ingester_tsdb_wal_writes_failed_total | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 232 | CortexIngesterTsdbHeadCompactionFailing | Prometheus | critical | none | > 0.05 | cortex_ingester_tsdb_compactions_failed_total | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 233 | CortexStore-gatewayBucketSyncFailure | Prometheus | critical | none | > 0 | cortex_bucket_stores_blocks_last_successful_sync_timestamp_seconds | component | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 234 | CortexCompactorHasNotRunCompaction | Prometheus | critical | none | > 86400 | cortex_compactor_last_successful_run_timestamp_seconds | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 235 | CortexAlertmanagerRingCheckFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_ring_check_errors_total | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 236 | CortexRulerTooManyFailedPushes | Prometheus | critical | none | > 1 | cortex_ruler_write_requests_failed_total, cortex_ruler_write_requests_total | instance, job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 237 | CortexAlertmanagerStatePersistFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_state_persist_failed_total | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 238 | CortexRuntimeConfigReloadFailure | Prometheus | critical | none | == 0 | cortex_runtime_config_last_reload_successful | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 239 | CortexAlertmanagerConfigSyncFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_sync_configs_failed_total | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 240 | CortexRulerConfigurationReloadFailure | Prometheus | medium | none | != 1 | cortex_ruler_config_last_reload_successful | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 241 | CouchdbNodeDown | Prometheus | critical | none | == 0 | couchdb_httpd_node_up, couchdb_httpd_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 242 | CouchdbAtomMemoryUsageCritical | Prometheus | critical | none | > 0.9 | couchdb_erlang_memory_atom_used, couchdb_erlang_memory_atom | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 243 | CouchdbOpenOsFilesCritical | Prometheus | critical | none | > 0.9 | couchdb_httpd_open_os_files | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 244 | CouchdbFileDescriptorsHigh | Prometheus | medium | none | > 0.85 | process_open_fds, process_max_fds | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 245 | CouchdbOpenDatabasesCritical | Prometheus | critical | none | > 0.9 | couchdb_httpd_open_databases | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 246 | Couchdb5xxErrorRatioHigh | Prometheus | critical | none | > 0.05 | couchdb_httpd_status_codes, couchdb_httpd_requests | code | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 247 | CouchdbTemporaryViewReadRateCritical | Prometheus | critical | none | > 100 | couchdb_httpd_temporary_view_reads | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 248 | CouchdbReplicatorManagerDied | Prometheus | critical | none | > 0 | couchdb_replicator_changes_manager_deaths | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 249 | CouchdbReplicatorQueueProcessDied | Prometheus | critical | none | > 0 | couchdb_replicator_changes_queue_deaths | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 250 | CouchdbReplicatorReaderProcessDied | Prometheus | critical | none | > 0 | couchdb_replicator_changes_reader_deaths | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 251 | CouchdbReplicatorFailedToStart | Prometheus | critical | none | > 0 | couchdb_replicator_failed_starts | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 252 | CouchdbReplicationClusterUnstable | Prometheus | critical | none | == 0 | couchdb_replicator_cluster_is_stable | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 253 | CouchdbCriticalLogEntries | Prometheus | critical | none | > 5 | couchdb_server_couch_log | level | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 254 | CouchdbReplicatorJobsCrashing | Prometheus | critical | none | > 0 | couchdb_replicator_jobs | metric | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 255 | CouchdbReplicatorConnectionOwnerCrashing | Prometheus | critical | none | > 0 | couchdb_replicator_connections | metric | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 256 | CouchdbReplicatorConnectionWorkerCrashing | Prometheus | critical | none | > 0 | couchdb_replicator_connections | metric | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 257 | CouchdbRequestLatencyCritical | Prometheus | critical | none | > 1000 | couchdb_httpd_request_time | metric | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 258 | CouchdbMangoQueriesScanningTooManyDocs | Prometheus | medium | none | > 50 | couchdb_mango_too_many_docs_scanned | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 259 | CouchdbMangoQueriesFailedDueToInvalidIndex | Prometheus | medium | none | > 5 | couchdb_mango_query_invalid_index | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 260 | CouchdbMangoDocsExaminedHigh | Prometheus | medium | none | > 1000 | couchdb_mango_docs_examined | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 261 | CouchdbReplicationReadFailures | Prometheus | medium | none | > 5 | couchdb_replicator_changes_read_failures | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 262 | Couchdb4xxErrorRateHigh | Prometheus | medium | none | > 5 | couchdb_httpd_status_codes | code | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 263 | CouchdbReplicatorJobsPending | Prometheus | medium | none | > 10 | couchdb_replicator_jobs | metric | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 264 | CouchdbRequestLatencyHigh | Prometheus | medium | none | > 500 | couchdb_httpd_request_time | metric | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 265 | DigitaloceanDropletDown | Prometheus | critical | none | == 0 | digitalocean_droplet_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 266 | DigitaloceanDatabaseDown | Prometheus | critical | none | == 0 | digitalocean_database_status | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 267 | DigitaloceanKubernetesClusterDown | Prometheus | critical | none | == 0 | digitalocean_kubernetes_cluster_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 268 | DigitaloceanLoadBalancerDown | Prometheus | critical | none | == 0 | digitalocean_loadbalancer_status | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 269 | DigitaloceanAccountNotActive | Prometheus | critical | none | != 1 | digitalocean_account_active | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 270 | DigitaloceanLoadBalancerNoBackends | Prometheus | medium | none | == 0 | digitalocean_loadbalancer_droplets | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 271 | DigitaloceanFloatingIpNotAssigned | Prometheus | medium | none | == 0 | digitalocean_floating_ipv4_active | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 272 | DigitaloceanActiveIncidents | Prometheus | medium | none | > 0 | digitalocean_incidents_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 273 | DigitaloceanExporterCollectionErrors | Prometheus | medium | none | > 3 | digitalocean_errors_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 274 | DigitaloceanDropletLimitApproaching | Prometheus | medium | none | > 80 | digitalocean_droplet_up, digitalocean_account_droplet_limit | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 275 | DigitaloceanMonthlySpendHigh | Prometheus | medium | none | > 100 | digitalocean_droplet_price_monthly, digitalocean_volume_size_bytes, digitalocean_snapshot_size_bytes | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 276 | ContainerKilled | Prometheus | medium | none | > 60 | container_last_seen | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 277 | ContainerAbsent | Prometheus | medium | none | - | container_last_seen | - | no-owner, no-data | fix: assign an owner and route | UNASSIGNED: find an owner |
| 278 | ContainerHighCpuUtilization | Prometheus | medium | none | > 80 | container_cpu_usage_seconds_total, container_spec_cpu_quota, container_spec_cpu_period | container, pod | no-owner, otel-metric, labels, unit, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 279 | ContainerHighThrottleRate | Prometheus | medium | none | > 0 | container_cpu_cfs_throttled_periods_total, container_cpu_cfs_periods_total | container, pod, namespace | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 280 | ContainerHighLowChangeCpuUsage | Prometheus | info | none | > 25 | container_cpu_usage_seconds_total | name, instance | no-owner, otel-metric, labels, unit, no-data | fix: assign an owner and route; map metric names to OTel; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 281 | ContainerLowCpuUtilization | Prometheus | info | none | < 20 | container_cpu_usage_seconds_total, container_spec_cpu_quota, container_spec_cpu_period | container, pod | no-owner, otel-metric, labels, unit, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 282 | ContainerHighMemoryUsage | Prometheus | medium | none | > 80 | container_memory_working_set_bytes, instance, name +1 more | name | no-owner, otel-metric, unit, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 283 | ContainerLowMemoryUsage | Prometheus | info | none | < 20 | container_memory_working_set_bytes, instance, name +1 more | name | no-owner, otel-metric, unit, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 284 | ContainerVolumeUsage | Prometheus | medium | none | > 80 | container_fs_inodes_free, instance, container_fs_inodes_total | name | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 285 | ContainerUnhealthy | Prometheus | medium | none | == 0 | container_health_state | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 286 | EbpfExporterNoEnabledConfigs | Prometheus | medium | none | == 0 | ebpf_exporter_enabled_configs | - | no-owner, no-data | fix: assign an owner and route | UNASSIGNED: find an owner |
| 287 | EbpfExporterProgramNotAttached | Prometheus | medium | none | == 0 | ebpf_exporter_ebpf_program_attached | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 288 | EbpfExporterDecoderErrors | Prometheus | medium | none | > 0.05 | ebpf_exporter_decoder_errors_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 289 | ElasticsearchClusterRed | Prometheus | critical | none | == 1 | elasticsearch_cluster_health_status | color | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 290 | ElasticsearchHealthyNodes | Prometheus | critical | none | < 3 | elasticsearch_cluster_health_number_of_nodes | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 291 | ElasticsearchHealthyDataNodes | Prometheus | critical | none | < 3 | elasticsearch_cluster_health_number_of_data_nodes | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 292 | ElasticsearchHighCpuUsage | Prometheus | medium | none | > 90 | elasticsearch_os_cpu_percent, elasticsearch_process_cpu_percent | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 293 | ElasticsearchHeapUsageTooHigh | Prometheus | critical | none | > 90 | elasticsearch_jvm_memory_used_bytes, elasticsearch_jvm_memory_max_bytes | area | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 294 | ElasticsearchHeapUsageWarning | Prometheus | medium | none | > 80 | elasticsearch_jvm_memory_used_bytes, elasticsearch_jvm_memory_max_bytes | area | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 295 | ElasticsearchDiskOutOfSpace | Prometheus | critical | none | < 10 | elasticsearch_filesystem_data_available_bytes, elasticsearch_filesystem_data_size_bytes | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 296 | ElasticsearchDiskSpaceLow | Prometheus | medium | none | < 20 | elasticsearch_filesystem_data_available_bytes, elasticsearch_filesystem_data_size_bytes | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 297 | ElasticsearchUnassignedShards | Prometheus | critical | none | > 0 | elasticsearch_cluster_health_unassigned_shards | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 298 | ElasticsearchClusterYellow | Prometheus | medium | none | == 1 | elasticsearch_cluster_health_status | color | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 299 | ElasticsearchRelocatingShardsTooLong | Prometheus | medium | none | > 0 | elasticsearch_cluster_health_relocating_shards | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 300 | ElasticsearchInitializingShardsTooLong | Prometheus | medium | none | > 0 | elasticsearch_cluster_health_initializing_shards | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 301 | ElasticsearchPendingTasks | Prometheus | medium | none | > 0 | elasticsearch_cluster_health_number_of_pending_tasks | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 302 | ElasticsearchNoNewDocuments | Prometheus | medium | none | < 1 | elasticsearch_indices_indexing_index_total | es_data_node | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 303 | ElasticsearchHighIndexingLatency | Prometheus | medium | none | > 0.01 | elasticsearch_indices_indexing_index_time_seconds_total, elasticsearch_indices_indexing_index_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 304 | ElasticsearchHighIndexingRate | Prometheus | medium | none | > 10000 | elasticsearch_indices_indexing_index_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 305 | ElasticsearchHighQueryRate | Prometheus | medium | none | > 100 | elasticsearch_indices_search_query_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 306 | ElasticsearchHighQueryLatency | Prometheus | medium | none | > 1 | elasticsearch_indices_search_query_time_seconds, elasticsearch_indices_search_query_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 307 | ElasticsearchHighThreadPoolRejectionRatio | Prometheus | medium | none | > 5 | elasticsearch_thread_pool_rejected_count, elasticsearch_thread_pool_completed_count | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 308 | ElasticsearchCircuitBreakerTripped | Prometheus | medium | none | > 0 | elasticsearch_breakers_tripped | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 309 | ElasticsearchRelocatingShards | Prometheus | info | none | > 0 | elasticsearch_cluster_health_relocating_shards | - | no-owner, duplicate | drop: exact duplicate of 'ElasticsearchRelocatingShardsTooLong'; migrate that one | UNASSIGNED: find an owner |
| 310 | ElasticsearchInitializingShards | Prometheus | info | none | > 0 | elasticsearch_cluster_health_initializing_shards | - | no-owner, duplicate | drop: exact duplicate of 'ElasticsearchInitializingShardsTooLong'; migrate that one | UNASSIGNED: find an owner |
| 311 | EnvoyServerNotLive | Prometheus | critical | none | != 1 | envoy_server_live | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 312 | EnvoyHighMemoryUsage | Prometheus | medium | none | > 90 | envoy_server_memory_allocated, envoy_server_memory_heap_size | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 313 | EnvoyGlobalDownstreamConnectionsOverflowing | Prometheus | critical | none | > 5 | envoy_listener_downstream_global_cx_overflow | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 314 | EnvoyDownstreamConnectionsOverflowing | Prometheus | medium | none | > 5 | envoy_listener_downstream_cx_overflow | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 315 | EnvoyHighDownstreamHttp5xxErrorRate | Prometheus | critical | none | > 5 | envoy_http_downstream_rq_xx, envoy_http_downstream_rq_completed | envoy_response_code_class, instance | no-owner, labels, unit, no-data, duplicate | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 316 | EnvoyClusterMembershipEmpty | Prometheus | critical | none | == 0 | envoy_cluster_membership_healthy | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 317 | EnvoyHighClusterUpstream5xxErrorRate | Prometheus | critical | none | > 5 | envoy_cluster_upstream_rq_xx, envoy_cluster_upstream_rq_completed | envoy_response_code_class | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 318 | EnvoyClusterCircuitBreakerTripped | Prometheus | critical | none | == 1 | envoy_cluster_circuit_breakers_default_cx_open, envoy_cluster_circuit_breakers_default_rq_open, envoy_cluster_circuit_breakers_default_cx_pool_open | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 319 | EnvoyNoHealthyUpstream | Prometheus | critical | none | > 3 | envoy_cluster_upstream_cx_none_healthy | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 320 | EnvoyHighDownstreamHttp4xxErrorRate | Prometheus | medium | none | > 10 | envoy_http_downstream_rq_xx, envoy_http_downstream_rq_completed | envoy_response_code_class, instance | no-owner, labels, unit, no-data, duplicate | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 321 | EnvoyClusterMembershipDegraded | Prometheus | medium | none | < 75 | envoy_cluster_membership_healthy, envoy_cluster_membership_total | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 322 | EnvoyHighClusterUpstreamConnectionFailures | Prometheus | medium | none | > 100 | envoy_cluster_upstream_cx_connect_fail | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 323 | EnvoyHighClusterUpstreamRequestTimeoutRate | Prometheus | medium | none | > 5 | envoy_cluster_upstream_rq_timeout, envoy_cluster_upstream_rq_completed | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 324 | EnvoyClusterHealthCheckFailures | Prometheus | medium | none | > 5 | envoy_cluster_health_check_failure | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 325 | EnvoyHighDownstreamRequestTimeoutRate | Prometheus | medium | none | > 5 | envoy_http_downstream_rq_timeout | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 326 | EnvoyHighClusterUpstream4xxErrorRate | Prometheus | medium | none | > 5 | envoy_cluster_upstream_rq_xx, envoy_cluster_upstream_rq_completed | envoy_response_code_class | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 327 | EnvoyClusterOutlierDetectionEjectionsActive | Prometheus | info | none | > 0 | envoy_cluster_outlier_detection_ejections_active | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 328 | EnvoySslCertificateExpired | Prometheus | critical | none | < 0 | envoy_server_days_until_first_cert_expiring | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 329 | EnvoyListenerSslConnectionErrors | Prometheus | medium | none | > 5 | envoy_listener_ssl_connection_error | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 330 | EnvoySslCertificateExpiringSoon | Prometheus | medium | none | < 7 | envoy_server_days_until_first_cert_expiring | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 331 | EtcdNoLeader | Prometheus | critical | none | == 0 | etcd_server_has_leader | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 332 | EtcdInsufficientMembersForQuorum | Prometheus | critical | none | == 1 | up | job, instance | no-owner, otel-metric, labels, no-data | fix: assign an owner and route; map metric names to OTel; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 333 | EtcdHighFsyncDurationsCritical | Prometheus | critical | none | > 1 | etcd_disk_wal_fsync_duration_seconds_bucket | instance, le | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 334 | EtcdHighFsyncDurations | Prometheus | medium | none | > 0.5 | etcd_disk_wal_fsync_duration_seconds_bucket | instance, le | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 335 | EtcdHighCommitDurations | Prometheus | medium | none | > 0.25 | etcd_disk_backend_commit_duration_seconds_bucket | instance, le | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 336 | EtcdDatabaseHighFragmentationRatio | Prometheus | medium | none | < 0.5 | etcd_mvcc_db_total_size_in_use_in_bytes, etcd_mvcc_db_total_size_in_bytes | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 337 | EtcdInsufficientMembers | Prometheus | critical | none | == 0 | etcd_server_id | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 338 | EtcdHighNumberOfFailedGrpcRequestsCritical | Prometheus | critical | none | > 0.05 | grpc_server_handled_total, grpc_service, grpc_method | grpc_code | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 339 | EtcdHighNumberOfFailedHttpRequestsCritical | Prometheus | critical | none | > 0.05 | etcd_http_failed_total, method, etcd_http_received_total | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 340 | EtcdHighNumberOfLeaderChanges | Prometheus | medium | none | > 2 | etcd_server_leader_changes_seen_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 341 | EtcdHighNumberOfFailedGrpcRequestsWarning | Prometheus | medium | none | > 0.01 | grpc_server_handled_total, grpc_service, grpc_method | grpc_code | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 342 | EtcdGrpcRequestsSlow | Prometheus | medium | none | > 0.15 | grpc_server_handling_seconds_bucket | grpc_method, grpc_type, grpc_service, le | no-owner, magic | fix: assign an owner and route | UNASSIGNED: find an owner |
| 343 | EtcdHighNumberOfFailedHttpRequestsWarning | Prometheus | medium | none | > 0.01 | etcd_http_failed_total, method, etcd_http_received_total | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 344 | EtcdHttpRequestsSlow | Prometheus | medium | none | > 0.15 | etcd_http_successful_duration_seconds_bucket | - | no-owner, magic | fix: assign an owner and route | UNASSIGNED: find an owner |
| 345 | EtcdMemberCommunicationSlow | Prometheus | medium | none | > 0.15 | etcd_network_peer_round_trip_time_seconds_bucket | instance, le | no-owner, labels, no-data, magic | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 346 | EtcdHighNumberOfFailedProposals | Prometheus | medium | none | > 5 | etcd_server_proposals_failed_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 347 | EtcdPeerCommunicationFailures | Prometheus | medium | none | > 0.01 | etcd_network_peer_sent_failures_total | To | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 348 | EtcdDatabaseQuotaLowSpace | Prometheus | critical | none | > 95 | etcd_mvcc_db_total_size_in_bytes, etcd_server_quota_backend_bytes | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 349 | EtcdExcessiveDatabaseGrowth | Prometheus | medium | none | - | etcd_mvcc_db_total_size_in_bytes, etcd_server_quota_backend_bytes | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 350 | ExternalSecretsSecretstoreNotReady | Prometheus | critical | none | == 1 | secretstore_status_condition | condition, status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 351 | ExternalSecretsClustersecretstoreNotReady | Prometheus | critical | none | == 1 | clustersecretstore_status_condition | condition, status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 352 | ExternalSecretsExternalsecretNotReady | Prometheus | medium | none | == 1 | externalsecret_status_condition | condition, status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 353 | ExternalSecretsPushsecretNotReady | Prometheus | medium | none | == 1 | pushsecret_status_condition | condition, status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 354 | ExternalSecretsProviderApiErrors | Prometheus | medium | none | > 0.05 | externalsecret_provider_api_calls_count | status, provider, call | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 355 | FluxKustomizationFailure | Prometheus | medium | none | > 0 | gotk_resource_info | ready, customresource_kind | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 356 | FluxHelmreleaseFailure | Prometheus | medium | none | > 0 | gotk_resource_info | ready, customresource_kind | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 357 | FluxSourceIssue | Prometheus | medium | none | > 0 | gotk_resource_info | ready, customresource_kind | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 358 | FluxImageIssue | Prometheus | medium | none | > 0 | gotk_resource_info | ready, customresource_kind | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 359 | FreeswitchDown | Prometheus | critical | none | == 0 | freeswitch_up | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 360 | FreeswitchSessionsCritical | Prometheus | critical | none | > 90 | freeswitch_session_active, freeswitch_session_limit | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 361 | FreeswitchSessionsWarning | Prometheus | medium | none | > 80 | freeswitch_session_active, freeswitch_session_limit | - | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 362 | GitlabGitalyCpuThrottled | Prometheus | medium | none | > 0.1 | gitaly_cgroup_cpu_cfs_throttled_seconds_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 363 | GitlabGitalyResourceExhausted | Prometheus | critical | none | > 1 | grpc_server_handled_total | job, grpc_code | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 364 | GitlabGitalyCircuitBreakerTripped | Prometheus | critical | none | > 0 | gitaly_circuit_breaker_transitions_total | to_state | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 365 | GitlabGitalyHighGrpcErrorRate | Prometheus | medium | none | > 5 | grpc_server_handled_total | job, grpc_code | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 366 | GitlabGitalyHighRpcLatency | Prometheus | medium | none | > 1 | grpc_server_handling_seconds_bucket | job, grpc_type, le | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 367 | GitlabGitalyAuthenticationFailures | Prometheus | medium | none | > 3 | gitaly_authentications_total | status | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 368 | GitlabPumaWorkersNotRunning | Prometheus | medium | none | - | puma_running_workers, puma_workers | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 369 | GitlabHighMemoryUsage | Prometheus | medium | none | > 2e+9 | process_resident_memory_bytes | job | no-owner, otel-metric, labels, no-data | fix: assign an owner and route; map metric names to OTel; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 370 | GitlabRubyHeapFragmentation | Prometheus | medium | none | > 0.5 | ruby_gc_stat_ext_heap_fragmentation | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 371 | GitlabPumaHighQueuedConnections | Prometheus | medium | none | > 5 | puma_queued_connections | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 372 | GitlabDatabaseConnectionPoolSaturation | Prometheus | medium | none | > 90 | gitlab_database_connection_pool_busy, gitlab_database_connection_pool_size | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 373 | GitlabDatabaseConnectionPoolDeadConnections | Prometheus | medium | none | > 0 | gitlab_database_connection_pool_dead | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 374 | GitlabDatabaseConnectionPoolWaiting | Prometheus | medium | none | > 0 | gitlab_database_connection_pool_waiting | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 375 | GitlabHighFileDescriptorUsage | Prometheus | medium | none | > 80 | process_open_fds, process_max_fds | job | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 376 | GitlabPumaHighThreadPoolUtilization | Prometheus | medium | none | > 90 | puma_active_connections, puma_max_threads | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 377 | GitlabPumaNoAvailablePoolCapacity | Prometheus | critical | none | == 0 | puma_pool_capacity | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 378 | GitlabHighHttpErrorRate | Prometheus | critical | none | > 5 | http_requests_total | status | no-owner, otel-metric, unit, no-data | fix: assign an owner and route; map metric names to OTel; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 379 | GitlabHighHttpRequestLatency | Prometheus | medium | none | > 10 | http_request_duration_seconds_bucket | le | no-owner, otel-metric, no-data | fix: assign an owner and route; map metric names to OTel; add a no-data or absence check | UNASSIGNED: find an owner |
| 380 | GitlabSidekiqJobsFailing | Prometheus | medium | none | > 0.1 | sidekiq_jobs_failed_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 381 | GitlabSidekiqQueueTooLarge | Prometheus | medium | none | - | sidekiq_running_jobs, sidekiq_concurrency | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 382 | GitlabSidekiqHighJobCompletionTime | Prometheus | medium | none | > 5 | sidekiq_jobs_completion_seconds_bucket | le, worker | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 383 | GitlabSidekiqHighQueueLatency | Prometheus | medium | none | > 5 | sidekiq_jobs_queue_duration_seconds_bucket | le | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 384 | GitlabCiPipelineCreationSlow | Prometheus | medium | none | > 30 | gitlab_ci_pipeline_creation_duration_seconds_bucket | le | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 385 | GitlabCiPipelineFailuresIncreasing | Prometheus | medium | none | > 0.05 | gitlab_ci_pipeline_failure_reasons | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 386 | GitlabRackUncaughtErrors | Prometheus | medium | none | > 0.05 | rack_uncaught_errors_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 387 | GitlabVersionMismatch | Prometheus | medium | none | > 1 | gitlab_build_info | version | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 388 | GitlabRubyThreadsSaturated | Prometheus | medium | none | - | gitlab_ruby_threads_running_threads, gitlab_ruby_threads_max_expected_threads | instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 389 | GitlabSidekiqQueueNotDraining | Prometheus | medium | none | > 0 | sidekiq_queue_size | name | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 390 | GitlabCiRunnerAuthenticationFailures | Prometheus | medium | none | > 5 | gitlab_ci_runner_authentication_failure_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 391 | GitlabWorkhorseHighErrorRate | Prometheus | critical | none | > 10 | gitlab_workhorse_http_request_duration_seconds_count | code | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 392 | GitlabWorkhorseHighLatency | Prometheus | medium | none | > 10 | gitlab_workhorse_http_request_duration_seconds_bucket | le | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 393 | GitlabWorkhorseHighIn-flightRequests | Prometheus | medium | none | > 100 | gitlab_workhorse_http_in_flight_requests | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 394 | GoGcCpuFractionHigh | Prometheus | medium | none | > 0.05 | go_gc_duration_seconds_sum | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 395 | GoMemoryUsageHigh | Prometheus | medium | none | > 90 | go_memstats_heap_alloc_bytes, go_memstats_sys_bytes | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 396 | GoHeapObjectsCountHigh | Prometheus | medium | none | > 10000000 | go_memstats_heap_objects | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 397 | GoHeapIn-useGrowing | Prometheus | medium | none | > 1e7 | go_memstats_heap_inuse_bytes | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 398 | GoMemoryLeak | Prometheus | medium | none | > 1e9 | go_memstats_alloc_bytes_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 399 | GoStackMemoryHigh | Prometheus | medium | none | > 1e9 | go_memstats_stack_inuse_bytes | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 400 | GoGoroutineCountHigh | Prometheus | medium | none | > 1000 | go_goroutines | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 401 | GoGcDurationHigh | Prometheus | medium | none | > 1 | go_gc_duration_seconds | quantile | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 402 | GoThreadCountHigh | Prometheus | medium | none | > 500 | go_threads | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 403 | GoGoroutineSpike | Prometheus | medium | none | > 10 | go_goroutines | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 404 | StackdriverExporterScrapeError | Prometheus | medium | none | > 0 | stackdriver_monitoring_last_scrape_error | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 405 | StackdriverExporterSlowScrape | Prometheus | medium | none | > 300 | stackdriver_monitoring_last_scrape_duration_seconds | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 406 | StackdriverExporterScrapeErrorsIncreasing | Prometheus | medium | none | > 5 | stackdriver_monitoring_scrape_errors_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 407 | StackdriverExporterScrapeStale | Prometheus | medium | none | > 600 | stackdriver_monitoring_last_scrape_timestamp | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 408 | StackdriverExporterHighApiCalls | Prometheus | medium | none | > 100 | stackdriver_monitoring_api_calls_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 409 | GrafanaAlloyServiceDown | Prometheus | critical | none | - | alloy_build_info | instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 410 | GrafanaAlloyOpentelemetryExporterFailingToSendData | Prometheus | medium | none | < 0.95 | - | job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 411 | GrafanaAlloyOpentelemetryReceiverRefusingData | Prometheus | critical | none | < 0.95 | - | job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 412 | GrafanaAlloyUnhealthyComponents | Prometheus | medium | none | > 0 | alloy_component_controller_running_components | health_type, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 413 | GrafanaAlloySlowComponentEvaluations | Prometheus | medium | none | > 0 | alloy_component_evaluation_slow_seconds | job, component_path, component_id | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 414 | GrafanaAlloyClusterNotConverging | Prometheus | medium | none | != 0 | cluster_node_peers | job, state | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 415 | GrafanaAlloyClusterNodeUnhealthy | Prometheus | medium | none | > 0 | cluster_node_gossip_health_score | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 416 | MimirCompactorNotRunningCompaction | Prometheus | critical | none | > 0 | cortex_compactor_last_successful_run_timestamp_seconds | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 417 | MimirRulerMissedEvaluations | Prometheus | medium | none | > 5 | cortex_prometheus_rule_group_iterations_missed_total, cortex_prometheus_rule_group_iterations_total | instance, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 418 | MimirMemoryMapAreasTooHigh | Prometheus | critical | none | > 80 | process_memory_map_areas, process_memory_map_areas_limit | job | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 419 | MimirIngesterReachingSeriesLimitCritical | Prometheus | critical | none | > 0 | cortex_ingester_memory_series, cortex_ingester_instance_limits | limit | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 420 | MimirIngesterReachingTenantsLimitCritical | Prometheus | critical | none | > 0 | cortex_ingester_memory_users, cortex_ingester_instance_limits | limit | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 421 | MimirIngesterInstanceHasNoTenants | Prometheus | medium | none | == 0 | cortex_ingester_memory_users | instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 422 | MimirIngesterReachingSeriesLimitWarning | Prometheus | medium | none | > 0 | cortex_ingester_memory_series, cortex_ingester_instance_limits | limit | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 423 | MimirIngesterReachingTenantsLimitWarning | Prometheus | medium | none | > 0 | cortex_ingester_memory_users, cortex_ingester_instance_limits | limit | no-owner, unit, duplicate | fix: assign an owner and route; rescale the threshold; merge with its near-duplicate | UNASSIGNED: find an owner |
| 424 | MimirCompactorHasRunOutOfDiskSpace | Prometheus | critical | none | >= 1 | cortex_compactor_disk_out_of_space_errors_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 425 | MimirIngesterHasUnshippedBlocks | Prometheus | critical | none | > 3600 | cortex_ingester_oldest_unshipped_block_timestamp_seconds | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 426 | MimirReachingTcpConnectionsLimit | Prometheus | critical | none | > 80 | cortex_tcp_connections, cortex_tcp_connections_limit | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 427 | MimirIngesterUnhealthy | Prometheus | critical | none | > 0 | cortex_ring_members | state, name, job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 428 | MimirRequestErrors | Prometheus | critical | none | > 1 | cortex_request_duration_seconds_count | status_code, route, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 429 | MimirSchedulerQueriesStuck | Prometheus | critical | none | > 0 | cortex_query_scheduler_queue_length | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 430 | MimirKvStoreFailure | Prometheus | critical | none | == 1 | cortex_kv_request_duration_seconds_count | status_code, job, kv_name | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 431 | MimirDistributorInflightRequestsHigh | Prometheus | critical | none | > 0 | cortex_distributor_inflight_push_requests, cortex_distributor_instance_limits | limit | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 432 | MimirIngesterTsdbHeadCompactionFailed | Prometheus | critical | none | > 0.05 | cortex_ingester_tsdb_compactions_failed_total | - | no-owner, duplicate | drop: exact duplicate of 'CortexIngesterTsdbHeadCompactionFailing'; migrate that one | UNASSIGNED: find an owner |
| 433 | MimirIngesterTsdbHeadTruncationFailed | Prometheus | critical | none | > 0.05 | cortex_ingester_tsdb_head_truncations_failed_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 434 | MimirIngesterTsdbCheckpointCreationFailed | Prometheus | critical | none | > 0.05 | cortex_ingester_tsdb_checkpoint_creations_failed_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 435 | MimirIngesterTsdbCheckpointDeletionFailed | Prometheus | critical | none | > 0.05 | cortex_ingester_tsdb_checkpoint_deletions_failed_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 436 | MimirIngesterTsdbWalWritesFailed | Prometheus | critical | none | > 0.05 | cortex_ingester_tsdb_wal_writes_failed_total | - | no-owner, duplicate | drop: exact duplicate of 'CortexIngesterTsdbWalWritesFailing'; migrate that one | UNASSIGNED: find an owner |
| 437 | MimirStoreGatewayHasNotSyncedBucket | Prometheus | critical | none | > 0 | cortex_bucket_stores_blocks_last_successful_sync_timestamp_seconds | component | no-owner, duplicate | drop: exact duplicate of 'CortexStore-gatewayBucketSyncFailure'; migrate that one | UNASSIGNED: find an owner |
| 438 | MimirBucketIndexNotUpdated | Prometheus | critical | none | > 2100 | cortex_bucket_index_last_successful_update_timestamp_seconds | user, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 439 | MimirCompactorNotCleaningUpBlocks | Prometheus | critical | none | > 0 | cortex_compactor_block_cleanup_last_successful_run_timestamp_seconds | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 440 | MimirCompactorHasConsecutiveFailures | Prometheus | critical | none | > 1 | cortex_compactor_runs_failed_total | reason | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 441 | MimirCompactorHasNotUploadedBlocks | Prometheus | critical | none | > 0 | thanos_objstore_bucket_last_successful_upload_time | component | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 442 | MimirRulerTooManyFailedPushes | Prometheus | critical | none | > 1 | cortex_ruler_write_requests_failed_total, cortex_ruler_write_requests_total | instance, job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 443 | MimirRulerTooManyFailedQueries | Prometheus | critical | none | > 1 | cortex_ruler_queries_failed_total, cortex_ruler_queries_total | instance, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 444 | MimirRulerFailedRingCheck | Prometheus | critical | none | > 0.05 | cortex_ruler_ring_check_errors_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 445 | MimirAlertmanagerSyncConfigsFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_sync_configs_failed_total | - | no-owner, duplicate | drop: exact duplicate of 'CortexAlertmanagerConfigSyncFailing'; migrate that one | UNASSIGNED: find an owner |
| 446 | MimirAlertmanagerRingCheckFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_ring_check_errors_total | - | no-owner, duplicate | drop: exact duplicate of 'CortexAlertmanagerRingCheckFailing'; migrate that one | UNASSIGNED: find an owner |
| 447 | MimirAlertmanagerStateMergeFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_partial_state_merges_failed_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 448 | MimirAlertmanagerReplicationFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_state_replication_failed_total | - | no-owner, duplicate | drop: exact duplicate of 'CortexAlertmanagerStateReplicationFailing'; migrate that one | UNASSIGNED: find an owner |
| 449 | MimirAlertmanagerPersistStateFailing | Prometheus | critical | none | > 0.05 | cortex_alertmanager_state_persist_failed_total | - | no-owner, duplicate | drop: exact duplicate of 'CortexAlertmanagerStatePersistFailing'; migrate that one | UNASSIGNED: find an owner |
| 450 | MimirGoThreadsTooHighCritical | Prometheus | critical | none | > 8000 | go_threads | job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 451 | MimirIngesterNotShippingBlocks | Prometheus | critical | none | > 4 | cortex_ingester_shipper_last_successful_upload_timestamp_seconds, cortex_ingester_ingested_samples_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 452 | MimirIngesterTsdbWalCorrupted | Prometheus | critical | none | > 1 | cortex_ingester_tsdb_wal_corruptions_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 453 | MimirCompactorNeverRunCompactionCritical | Prometheus | critical | none | == 0 | cortex_compactor_last_successful_run_timestamp_seconds | - | no-owner, duplicate | fix: assign an owner and route | UNASSIGNED: find an owner |
| 454 | MimirCacheRequestErrors | Prometheus | medium | none | > 5 | thanos_cache_operation_failures_total, thanos_cache_operations_total | name, operation, job | no-owner, labels, unit, no-data | fix: assign an owner and route; rename label keys; rescale the threshold; add a no-data or absence check | UNASSIGNED: find an owner |
| 455 | MimirRulerInstanceHasNoRuleGroups | Prometheus | medium | none | == 0 | cortex_ruler_managers_total | instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 456 | MimirIngestedDataTooFarInTheFuture | Prometheus | medium | none | > 3600 | cortex_ingester_tsdb_head_max_timestamp_seconds | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 457 | MimirStoreGatewayTooManyFailedOperations | Prometheus | medium | none | > 0.05 | thanos_objstore_bucket_operation_failures_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 458 | MimirRingMembersMismatch | Prometheus | medium | none | - | cortex_ring_members | name, job, instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 459 | MimirIngesterTsdbWalTruncationFailed | Prometheus | medium | none | > 0.05 | cortex_ingester_tsdb_wal_truncations_failed_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 460 | MimirStoreGatewayNoSyncedTenants | Prometheus | medium | none | == 0 | cortex_bucket_stores_tenants_synced | component, instance, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 461 | MimirCompactorSkippedBlocks | Prometheus | medium | none | > 0 | cortex_compactor_blocks_marked_for_no_compaction_total | - | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 462 | MimirAlertmanagerInitialSyncFailed | Prometheus | medium | none | > 0 | cortex_alertmanager_state_initial_sync_completed_total | outcome | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 463 | MimirAlertmanagerInstanceHasNoTenants | Prometheus | medium | none | == 0 | cortex_alertmanager_tenants_owned | instance | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 464 | MimirGossipMembersCountTooHigh | Prometheus | medium | none | - | memberlist_client_cluster_members_count, up | job | no-owner, otel-metric, labels, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 465 | MimirGossipMembersCountTooLow | Prometheus | medium | none | - | memberlist_client_cluster_members_count, up | job | no-owner, otel-metric, labels, no-data, duplicate | fix: assign an owner and route; map metric names to OTel; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 466 | MimirGoThreadsTooHighWarning | Prometheus | medium | none | > 5000 | go_threads | job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 467 | MimirCompactorNeverRunCompactionWarning | Prometheus | medium | none | == 0 | cortex_compactor_last_successful_run_timestamp_seconds | - | no-owner, duplicate | drop: exact duplicate of 'MimirCompactorNeverRunCompactionCritical'; migrate that one | UNASSIGNED: find an owner |
| 468 | MimirRequestLatencyHigh | Prometheus | medium | none | > 2.5 | cortex_request_duration_seconds_bucket | route, job, le | no-owner, labels, no-data, magic | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 469 | MimirInconsistentRuntimeConfig | Prometheus | critical | none | > 1 | cortex_runtime_config_hash | job, sha256 | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 470 | MimirBadRuntimeConfig | Prometheus | critical | none | > 0 | cortex_runtime_config_last_reload_successful | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 471 | TempoLiveStoreUnhealthy | Prometheus | critical | none | > 0 | tempo_ring_members | state, name, job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 472 | TempoMetricsGeneratorUnhealthy | Prometheus | critical | none | > 0 | tempo_ring_members | state, name, job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 473 | TempoCompactionsFailing | Prometheus | critical | none | > 2 | tempodb_compaction_errors_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 474 | TempoPollsFailing | Prometheus | critical | none | > 2 | tempodb_blocklist_poll_errors_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 475 | TempoTenantIndexFailures | Prometheus | critical | none | > 2 | tempodb_blocklist_tenant_index_errors_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 476 | TempoNoTenantIndexBuilders | Prometheus | critical | none | == 0 | tempodb_blocklist_tenant_index_builder, tempodb_blocklist_length | tenant | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 477 | TempoTenantIndexTooOld | Prometheus | critical | none | > 600 | tempodb_blocklist_tenant_index_age_seconds | tenant | no-owner | fix: assign an owner and route | UNASSIGNED: find an owner |
| 478 | TempoBlockListRisingQuickly | Prometheus | critical | none | > 40 | tempodb_blocklist_length | - | no-owner, unit | fix: assign an owner and route; rescale the threshold | UNASSIGNED: find an owner |
| 479 | TempoCompactionTooManyOutstandingBlocksCritical | Prometheus | critical | none | > 250 | tempodb_compaction_outstanding_blocks | instance | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 480 | TempoDistributorUsageTrackerErrors | Prometheus | critical | none | > 0.05 | tempo_distributor_usage_tracker_errors_total | job, reason | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 481 | TempoMetricsGeneratorProcessorUpdatesFailing | Prometheus | critical | none | > 2 | tempo_metrics_generator_active_processors_update_failed_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 482 | TempoMetricsGeneratorCollectionsFailing | Prometheus | critical | none | > 2 | tempo_metrics_generator_registry_collections_failed_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 483 | TempoDistributorKafkaProduceFailures | Prometheus | critical | none | > 0.1 | tempo_distributor_produce_failures_total, tempo_distributor_produce_records_total | reason, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 484 | TempoLiveStoreAllOwnersLagging | Prometheus | critical | none | > 300 | tempo_ingest_group_partition_lag_seconds | container, job, partition | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 485 | TempoLiveStorePartitionLagCritical | Prometheus | critical | none | > 1200 | tempo_ingest_group_partition_lag_seconds | container | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 486 | TempoLiveStorePartitionsUnowned | Prometheus | critical | none | - | tempo_partition_ring_partitions, tempo_live_store_partition_owned | name, state, job, partition | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 487 | TempoBlockBuilderPartitionLagCritical | Prometheus | critical | none | > 300 | tempo_ingest_group_partition_lag_seconds | container | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 488 | TempoBackendSchedulerJobsFailing | Prometheus | critical | none | > 5 | tempo_backend_scheduler_jobs_failed_total, tempo_backend_scheduler_jobs_created_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 489 | TempoMetricsGeneratorPartitionLagCritical | Prometheus | critical | none | > 900 | tempo_ingest_group_partition_lag_seconds | container | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 490 | TempoBlockBuildersPartitionsMismatch | Prometheus | critical | none | - | tempo_partition_ring_partitions, tempo_block_builder_owned_partitions | name, state, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 491 | TempoDistributorUnhealthy | Prometheus | medium | none | > 0 | tempo_ring_members | state, name, job | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 492 | TempoCompactionTooManyOutstandingBlocksWarning | Prometheus | medium | none | > 100 | tempodb_compaction_outstanding_blocks | instance | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 493 | TempoMetricsGeneratorServiceGraphsDroppingSpans | Prometheus | medium | none | > 0.5 | tempo_metrics_generator_processor_service_graphs_dropped_spans_total, tempo_metrics_generator_spans_received_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 494 | TempoMemcachedErrorsElevated | Prometheus | medium | none | > 20 | tempo_memcache_request_duration_seconds_count | status_code, name, job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 495 | TempoLiveStorePartitionLagWarning | Prometheus | medium | none | > 200 | tempo_ingest_group_partition_lag_seconds | container | no-owner, labels, no-data, duplicate | fix: assign an owner and route; rename label keys; add a no-data or absence check; merge with its near-duplicate | UNASSIGNED: find an owner |
| 496 | TempoBlockBuilderPartitionLagWarning | Prometheus | medium | none | > 200 | tempo_ingest_group_partition_lag_seconds | container | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 497 | TempoBadOverrides | Prometheus | critical | none | > 0 | tempo_runtime_config_last_reload_successful | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 498 | TempoUserConfigurableOverridesReloadFailing | Prometheus | critical | none | > 5 | tempo_overrides_user_configurable_overrides_reload_failed_total | job | no-owner, labels, no-data | fix: assign an owner and route; rename label keys; add a no-data or absence check | UNASSIGNED: find an owner |
| 499 | ProviderFailedBecauseNet_versionFailed | Prometheus | critical | none | == 1 | eth_rpc_status | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |
| 500 | ProviderFailedBecauseGetGenesisFailed | Prometheus | critical | none | == 2 | eth_rpc_status | - | no-owner, duplicate | fix: assign an owner and route; merge with its near-duplicate | UNASSIGNED: find an owner |

_...and 733 more. Use --json or --csv-out for the full list._

## Flags in detail

### No owner or route (1233)

Nobody is clearly responsible. Either it notifies no one, or only a catch-all route sees it, and nobody can say whether it is still needed.

| # | Alert | Source | Detail |
|---|---|---|---|
| 1 | ApacheDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 2 | ApacheWorkersLoad | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 3 | ApacheResponseTimeTooHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 4 | ApacheRestart | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 5 | FlinkJobIsNotRunning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 6 | FlinkTaskmanagerHeapMemoryHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 7 | FlinkJobmanagerHeapMemoryHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 8 | FlinkNoTaskmanagersRegistered | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 9 | FlinkAllTaskSlotsUsed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 10 | FlinkJobRestartIncreasing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 11 | FlinkCheckpointFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 12 | FlinkCheckpointDurationHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 13 | FlinkTaskBackpressured | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 14 | FlinkTaskHighBackpressureTime | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 15 | FlinkTaskmanagerGcTimeHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 16 | FlinkNoRecordsProcessed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 17 | SparkWorkerMemoryExhausted | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 18 | SparkExecutorHighDiskSpill | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 19 | SparkNoAliveWorkers | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 20 | SparkExecutorAllTasksFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 21 | SparkTooManyWaitingApps | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 22 | SparkWorkerCoresExhausted | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 23 | SparkExecutorHighGcTime | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 24 | SparkExecutorHighTaskFailureRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 25 | ApcUpsLowBatteryVoltage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 26 | ApcUpsHighTemperature | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 27 | ApcUpsBatteryNearlyEmpty | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 28 | ApcUpsLessThan15MinutesOfBatteryTimeRemaining | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 29 | ApcUpsAcInputOutage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 30 | ApcUpsHighLoad | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 31 | ArgocdServiceNotSynced | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 32 | ArgocdServiceUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 33 | ArgocdApplicationSyncFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 34 | ArgocdClusterConnectionError | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 35 | ArgocdGitFetchFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 36 | ArgocdHighGrpcErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 37 | ArgocdRepoServerTooManyPendingRequests | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 38 | ArgocdRepoServerSlowGitOperations | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 39 | ArgocdApplicationControllerSlowReconciliation | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 40 | AwsEc2HighCpuUtilization | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 41 | AwsRdsHighCpuUtilization | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 42 | AwsRdsLowFreeStorageSpace | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 43 | AwsRdsHighDatabaseConnections | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 44 | AwsAlbUnhealthyTargets | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 45 | AwsAlbHigh5xxErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 46 | CloudwatchExporterScrapeError | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 47 | CloudwatchExporterSlowScrape | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 48 | CloudwatchApiHighRequestRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 49 | AwsSqsQueueMessagesVisible | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 50 | AwsSqsMessageAgeTooOld | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 51 | AwsAlbHighTargetResponseTime | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 52 | AwsLambdaHighErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 53 | AzureApiReadRateLimitApproaching | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 54 | AzureApiWriteRateLimitApproaching | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 55 | AzureExporterSlowCollection | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 56 | BlackboxProbeFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 57 | BlackboxProbeHttpFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 58 | BlackboxProbeLowUptime | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 59 | BlackboxSlowProbe | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 60 | BlackboxProbeSlowHttp | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 61 | BlackboxProbeSlowPing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 62 | BlackboxSslCertificateWillExpireVerySoon | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 63 | BlackboxSslCertificateExpired | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 64 | BlackboxConfigurationReloadFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 65 | BlackboxSslCertificateWillExpireSoon | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 66 | CaddyReverseProxyDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 67 | CaddyHighHttp4xxErrorRateService | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 68 | CaddyHighHttp5xxErrorRateService | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 69 | CassandraHintsCount | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 70 | CassandraNodeDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 71 | CassandraConnectionTimeoutsTotal(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 72 | CassandraStorageExceptions(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 73 | CassandraTombstoneDump(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 74 | CassandraClientRequestUnavailableWrite(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 75 | CassandraClientRequestUnavailableRead(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 76 | CassandraClientRequestWriteFailure(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 77 | CassandraClientRequestReadFailure(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 78 | CassandraCompactionTaskPending | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 79 | CassandraViewwriteLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 80 | CassandraCommitlogPendingTasks(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 81 | CassandraCompactionExecutorBlockedTasks(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 82 | CassandraFlushWriterBlockedTasks(criteo) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 83 | CassandraRepairPendingTasks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 84 | CassandraRepairBlockedTasks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 85 | CassandraCacheHitRateKeyCache | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 86 | CassandraAuthenticationFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 87 | CassandraNodeIsUnavailable | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 88 | CassandraConnectionTimeoutsTotal(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 89 | CassandraStorageExceptions(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 90 | CassandraTombstoneDump(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 91 | CassandraClientRequestUnavailableWrite(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 92 | CassandraClientRequestUnavailableRead(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 93 | CassandraClientRequestWriteFailure(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 94 | CassandraClientRequestReadFailure(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 95 | CassandraManyCompactionTasksArePending | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 96 | CassandraCommitlogPendingTasks(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 97 | CassandraCompactionExecutorBlockedTasks(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 98 | CassandraFlushWriterBlockedTasks(instaclustr) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 99 | CephOsdDown(>=10%) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 100 | CephPgDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 101 | CephMonitorQuorumAtRisk | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 102 | CephOsdDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 103 | CephMonitorDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 104 | CephMonitorLowSpace | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 105 | CephOsdNearFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 106 | CephOsdReweighted | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 107 | CephPgBackfillFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 108 | CephMonitorClockSkew | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 109 | CephHealthError | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 110 | CephPgIncomplete | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 111 | CephPgUnavailable | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 112 | CephOsdFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 113 | CephDaemonCrashDetected | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 114 | CephMdsUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 115 | CephHealthWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 116 | CephHighOsdLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 117 | CephPgInconsistent | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 118 | CephPgActivationLong | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 119 | CephPoolNearFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 120 | CephPoolBackfillFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 121 | CephPgNotScrubbed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 122 | CephPgNotDeepScrubbed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 123 | CephSlowOps | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 124 | CephPoolFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 125 | Cert-managerAbsent | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 126 | Cert-managerCertificateNotReady | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 127 | Cert-managerHittingAcmeRateLimits | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 128 | Cert-managerCertificateExpiringSoon | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 129 | CiliumAgentUnreachableNodes | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 130 | CiliumAgentUnreachableHealthEndpoints | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 131 | CiliumOperatorExhaustedIpamIps | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 132 | CiliumAgentHighDeniedRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 133 | CiliumAgentConntrackTableFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 134 | CiliumAgentNatTableFull | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 135 | CiliumClustermeshRemoteClusterNotReady | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 136 | CiliumClustermeshRemoteClusterFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 137 | CiliumKvstoremeshRemoteClusterNotReady | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 138 | CiliumKvstoremeshRemoteClusterFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 139 | CiliumKvstoremeshSyncErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 140 | CiliumAgentFailingControllers | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 141 | CiliumAgentEndpointFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 142 | CiliumAgentEndpointRegenerationFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 143 | CiliumAgentEndpointUpdateFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 144 | CiliumAgentMapOperationFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 145 | CiliumAgentBpfMapPressure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 146 | CiliumAgentConntrackFailedGarbageCollection | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 147 | CiliumAgentHighDropRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 148 | CiliumAgentPolicyMapPressure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 149 | CiliumAgentPolicyImportErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 150 | CiliumAgentPolicyImplementationDelay | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 151 | CiliumNode-localHighIdentityAllocation | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 152 | CiliumClusterHighIdentityAllocation | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 153 | CiliumOperatorLowAvailableIpamIps | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 154 | CiliumOperatorIpamInterfaceCreationRateHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 155 | CiliumAgentApiErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 156 | CiliumHubbleLostEvents | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 157 | CiliumHubbleHighDnsErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 158 | CiliumAgentEndpointCreateFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 159 | CiliumAgentKubernetesClientErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 160 | ClickhouseNodeDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 161 | ClickhouseNoAvailableReplicas | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 162 | ClickhouseNoLiveReplicas | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 163 | ClickhouseInterserverConnectionIssues | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 164 | ClickhouseZookeeperConnectionIssues | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 165 | ClickhouseMemoryUsageCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 166 | ClickhouseMemoryUsageWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 167 | ClickhouseDiskSpaceCriticalOnDefault | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 168 | ClickhouseDiskSpaceLowOnDefault | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 169 | ClickhouseTooManyPartsPerPartition | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 170 | ClickhouseHighNetworkUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 171 | ClickhouseHighTcpConnections | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 172 | ClickhouseReplicaErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 173 | ClickhouseReadonlyReplica | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 174 | ClickhouseReplicatedDataLoss | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 175 | ClickhouseZookeeperHardwareException | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 176 | ClickhouseDistributedRejectedInserts | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 177 | ClickhouseReplicationLag | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 178 | ClickhouseRejectedInsertQueries | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 179 | ClickhouseDelayedInsertQueries | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 180 | ClickhouseDiskSpaceLowOnBackups | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 181 | ClickhouseAuthenticationFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 182 | ClickhouseAccessDeniedErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 183 | CloudflareLoadBalancerPoolUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 184 | CloudflareHttp5xxErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 185 | CloudflareHttp4xxErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 186 | CloudflareHighThreatCount | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 187 | CloudflareHighRequestRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 188 | CloudnativepgInstanceDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 189 | CloudnativepgReplicaNotStreaming | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 190 | CloudnativepgReplicationLag(>5m) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 191 | CloudnativepgInactiveReplicationSlot | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 192 | CloudnativepgWalArchivingFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 193 | CloudnativepgWalSegmentsWaitingForArchive(>10) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 194 | CloudnativepgInstanceFenced | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 195 | CloudnativepgMetricsCollectionErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 196 | ClusterAutoscalerMainLoopStalled | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 197 | ClusterAutoscalerClusterNotSafeToAutoscale | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 198 | ClusterAutoscalerNodeCountNearMaximum(>80%) | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 199 | ClusterAutoscalerNodeGroupAtMaximumSize | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 200 | ClusterAutoscalerNodeGroupUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 201 | ClusterAutoscalerUnschedulablePods | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 202 | ClusterAutoscalerFailedScale-up | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 203 | ClusterAutoscalerErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 204 | ConsulMissingMasterNode | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 205 | ConsulAgentUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 206 | ConsulServiceHealthcheckFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 207 | ConsulHasNoRaftLeader | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 208 | ConsulExporterQueryFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 209 | CorednsForwardPluginServfailRateCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 210 | CorednsPanicCount | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 211 | CorednsHighQueryLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 212 | CorednsServfailErrorRateCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 213 | CorednsForwardPluginHighLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 214 | CorednsForwardAllUpstreamsBroken | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 215 | CorednsServfailErrorRateHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 216 | CorednsForwardPluginServfailRateHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 217 | CorednsForwardUpstreamHealthcheckFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 218 | CortexNotConnectedToAlertmanager | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 219 | CortexAlertmanagerStateReplicationFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 220 | CortexRulerMissedEvaluations | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 221 | CortexCompactorHasNotUploadedBlocks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 222 | CortexNotificationsAreBeingDropped | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 223 | CortexNotificationErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 224 | CortexIngesterUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 225 | CortexFrontendQueriesStuck | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 226 | CortexRequestErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 227 | CortexKvStoreFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 228 | CortexQuery-schedulerQueriesStuck | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 229 | CortexIngesterHasNotShippedBlocks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 230 | CortexIngesterTsdbWalCorrupted | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 231 | CortexIngesterTsdbWalWritesFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 232 | CortexIngesterTsdbHeadCompactionFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 233 | CortexStore-gatewayBucketSyncFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 234 | CortexCompactorHasNotRunCompaction | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 235 | CortexAlertmanagerRingCheckFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 236 | CortexRulerTooManyFailedPushes | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 237 | CortexAlertmanagerStatePersistFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 238 | CortexRuntimeConfigReloadFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 239 | CortexAlertmanagerConfigSyncFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 240 | CortexRulerConfigurationReloadFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 241 | CouchdbNodeDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 242 | CouchdbAtomMemoryUsageCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 243 | CouchdbOpenOsFilesCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 244 | CouchdbFileDescriptorsHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 245 | CouchdbOpenDatabasesCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 246 | Couchdb5xxErrorRatioHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 247 | CouchdbTemporaryViewReadRateCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 248 | CouchdbReplicatorManagerDied | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 249 | CouchdbReplicatorQueueProcessDied | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 250 | CouchdbReplicatorReaderProcessDied | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 251 | CouchdbReplicatorFailedToStart | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 252 | CouchdbReplicationClusterUnstable | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 253 | CouchdbCriticalLogEntries | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 254 | CouchdbReplicatorJobsCrashing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 255 | CouchdbReplicatorConnectionOwnerCrashing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 256 | CouchdbReplicatorConnectionWorkerCrashing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 257 | CouchdbRequestLatencyCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 258 | CouchdbMangoQueriesScanningTooManyDocs | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 259 | CouchdbMangoQueriesFailedDueToInvalidIndex | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 260 | CouchdbMangoDocsExaminedHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 261 | CouchdbReplicationReadFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 262 | Couchdb4xxErrorRateHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 263 | CouchdbReplicatorJobsPending | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 264 | CouchdbRequestLatencyHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 265 | DigitaloceanDropletDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 266 | DigitaloceanDatabaseDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 267 | DigitaloceanKubernetesClusterDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 268 | DigitaloceanLoadBalancerDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 269 | DigitaloceanAccountNotActive | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 270 | DigitaloceanLoadBalancerNoBackends | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 271 | DigitaloceanFloatingIpNotAssigned | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 272 | DigitaloceanActiveIncidents | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 273 | DigitaloceanExporterCollectionErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 274 | DigitaloceanDropletLimitApproaching | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 275 | DigitaloceanMonthlySpendHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 276 | ContainerKilled | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 277 | ContainerAbsent | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 278 | ContainerHighCpuUtilization | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 279 | ContainerHighThrottleRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 280 | ContainerHighLowChangeCpuUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 281 | ContainerLowCpuUtilization | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 282 | ContainerHighMemoryUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 283 | ContainerLowMemoryUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 284 | ContainerVolumeUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 285 | ContainerUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 286 | EbpfExporterNoEnabledConfigs | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 287 | EbpfExporterProgramNotAttached | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 288 | EbpfExporterDecoderErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 289 | ElasticsearchClusterRed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 290 | ElasticsearchHealthyNodes | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 291 | ElasticsearchHealthyDataNodes | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 292 | ElasticsearchHighCpuUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 293 | ElasticsearchHeapUsageTooHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 294 | ElasticsearchHeapUsageWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 295 | ElasticsearchDiskOutOfSpace | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 296 | ElasticsearchDiskSpaceLow | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 297 | ElasticsearchUnassignedShards | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 298 | ElasticsearchClusterYellow | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 299 | ElasticsearchRelocatingShardsTooLong | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 300 | ElasticsearchInitializingShardsTooLong | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 301 | ElasticsearchPendingTasks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 302 | ElasticsearchNoNewDocuments | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 303 | ElasticsearchHighIndexingLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 304 | ElasticsearchHighIndexingRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 305 | ElasticsearchHighQueryRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 306 | ElasticsearchHighQueryLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 307 | ElasticsearchHighThreadPoolRejectionRatio | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 308 | ElasticsearchCircuitBreakerTripped | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 309 | ElasticsearchRelocatingShards | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 310 | ElasticsearchInitializingShards | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 311 | EnvoyServerNotLive | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 312 | EnvoyHighMemoryUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 313 | EnvoyGlobalDownstreamConnectionsOverflowing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 314 | EnvoyDownstreamConnectionsOverflowing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 315 | EnvoyHighDownstreamHttp5xxErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 316 | EnvoyClusterMembershipEmpty | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 317 | EnvoyHighClusterUpstream5xxErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 318 | EnvoyClusterCircuitBreakerTripped | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 319 | EnvoyNoHealthyUpstream | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 320 | EnvoyHighDownstreamHttp4xxErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 321 | EnvoyClusterMembershipDegraded | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 322 | EnvoyHighClusterUpstreamConnectionFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 323 | EnvoyHighClusterUpstreamRequestTimeoutRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 324 | EnvoyClusterHealthCheckFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 325 | EnvoyHighDownstreamRequestTimeoutRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 326 | EnvoyHighClusterUpstream4xxErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 327 | EnvoyClusterOutlierDetectionEjectionsActive | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 328 | EnvoySslCertificateExpired | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 329 | EnvoyListenerSslConnectionErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 330 | EnvoySslCertificateExpiringSoon | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 331 | EtcdNoLeader | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 332 | EtcdInsufficientMembersForQuorum | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 333 | EtcdHighFsyncDurationsCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 334 | EtcdHighFsyncDurations | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 335 | EtcdHighCommitDurations | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 336 | EtcdDatabaseHighFragmentationRatio | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 337 | EtcdInsufficientMembers | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 338 | EtcdHighNumberOfFailedGrpcRequestsCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 339 | EtcdHighNumberOfFailedHttpRequestsCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 340 | EtcdHighNumberOfLeaderChanges | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 341 | EtcdHighNumberOfFailedGrpcRequestsWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 342 | EtcdGrpcRequestsSlow | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 343 | EtcdHighNumberOfFailedHttpRequestsWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 344 | EtcdHttpRequestsSlow | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 345 | EtcdMemberCommunicationSlow | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 346 | EtcdHighNumberOfFailedProposals | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 347 | EtcdPeerCommunicationFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 348 | EtcdDatabaseQuotaLowSpace | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 349 | EtcdExcessiveDatabaseGrowth | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 350 | ExternalSecretsSecretstoreNotReady | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 351 | ExternalSecretsClustersecretstoreNotReady | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 352 | ExternalSecretsExternalsecretNotReady | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 353 | ExternalSecretsPushsecretNotReady | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 354 | ExternalSecretsProviderApiErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 355 | FluxKustomizationFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 356 | FluxHelmreleaseFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 357 | FluxSourceIssue | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 358 | FluxImageIssue | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 359 | FreeswitchDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 360 | FreeswitchSessionsCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 361 | FreeswitchSessionsWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 362 | GitlabGitalyCpuThrottled | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 363 | GitlabGitalyResourceExhausted | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 364 | GitlabGitalyCircuitBreakerTripped | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 365 | GitlabGitalyHighGrpcErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 366 | GitlabGitalyHighRpcLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 367 | GitlabGitalyAuthenticationFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 368 | GitlabPumaWorkersNotRunning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 369 | GitlabHighMemoryUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 370 | GitlabRubyHeapFragmentation | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 371 | GitlabPumaHighQueuedConnections | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 372 | GitlabDatabaseConnectionPoolSaturation | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 373 | GitlabDatabaseConnectionPoolDeadConnections | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 374 | GitlabDatabaseConnectionPoolWaiting | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 375 | GitlabHighFileDescriptorUsage | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 376 | GitlabPumaHighThreadPoolUtilization | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 377 | GitlabPumaNoAvailablePoolCapacity | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 378 | GitlabHighHttpErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 379 | GitlabHighHttpRequestLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 380 | GitlabSidekiqJobsFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 381 | GitlabSidekiqQueueTooLarge | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 382 | GitlabSidekiqHighJobCompletionTime | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 383 | GitlabSidekiqHighQueueLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 384 | GitlabCiPipelineCreationSlow | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 385 | GitlabCiPipelineFailuresIncreasing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 386 | GitlabRackUncaughtErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 387 | GitlabVersionMismatch | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 388 | GitlabRubyThreadsSaturated | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 389 | GitlabSidekiqQueueNotDraining | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 390 | GitlabCiRunnerAuthenticationFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 391 | GitlabWorkhorseHighErrorRate | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 392 | GitlabWorkhorseHighLatency | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 393 | GitlabWorkhorseHighIn-flightRequests | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 394 | GoGcCpuFractionHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 395 | GoMemoryUsageHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 396 | GoHeapObjectsCountHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 397 | GoHeapIn-useGrowing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 398 | GoMemoryLeak | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 399 | GoStackMemoryHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 400 | GoGoroutineCountHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 401 | GoGcDurationHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 402 | GoThreadCountHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 403 | GoGoroutineSpike | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 404 | StackdriverExporterScrapeError | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 405 | StackdriverExporterSlowScrape | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 406 | StackdriverExporterScrapeErrorsIncreasing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 407 | StackdriverExporterScrapeStale | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 408 | StackdriverExporterHighApiCalls | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 409 | GrafanaAlloyServiceDown | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 410 | GrafanaAlloyOpentelemetryExporterFailingToSendData | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 411 | GrafanaAlloyOpentelemetryReceiverRefusingData | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 412 | GrafanaAlloyUnhealthyComponents | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 413 | GrafanaAlloySlowComponentEvaluations | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 414 | GrafanaAlloyClusterNotConverging | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 415 | GrafanaAlloyClusterNodeUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 416 | MimirCompactorNotRunningCompaction | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 417 | MimirRulerMissedEvaluations | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 418 | MimirMemoryMapAreasTooHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 419 | MimirIngesterReachingSeriesLimitCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 420 | MimirIngesterReachingTenantsLimitCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 421 | MimirIngesterInstanceHasNoTenants | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 422 | MimirIngesterReachingSeriesLimitWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 423 | MimirIngesterReachingTenantsLimitWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 424 | MimirCompactorHasRunOutOfDiskSpace | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 425 | MimirIngesterHasUnshippedBlocks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 426 | MimirReachingTcpConnectionsLimit | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 427 | MimirIngesterUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 428 | MimirRequestErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 429 | MimirSchedulerQueriesStuck | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 430 | MimirKvStoreFailure | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 431 | MimirDistributorInflightRequestsHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 432 | MimirIngesterTsdbHeadCompactionFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 433 | MimirIngesterTsdbHeadTruncationFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 434 | MimirIngesterTsdbCheckpointCreationFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 435 | MimirIngesterTsdbCheckpointDeletionFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 436 | MimirIngesterTsdbWalWritesFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 437 | MimirStoreGatewayHasNotSyncedBucket | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 438 | MimirBucketIndexNotUpdated | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 439 | MimirCompactorNotCleaningUpBlocks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 440 | MimirCompactorHasConsecutiveFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 441 | MimirCompactorHasNotUploadedBlocks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 442 | MimirRulerTooManyFailedPushes | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 443 | MimirRulerTooManyFailedQueries | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 444 | MimirRulerFailedRingCheck | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 445 | MimirAlertmanagerSyncConfigsFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 446 | MimirAlertmanagerRingCheckFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 447 | MimirAlertmanagerStateMergeFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 448 | MimirAlertmanagerReplicationFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 449 | MimirAlertmanagerPersistStateFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 450 | MimirGoThreadsTooHighCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 451 | MimirIngesterNotShippingBlocks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 452 | MimirIngesterTsdbWalCorrupted | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 453 | MimirCompactorNeverRunCompactionCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 454 | MimirCacheRequestErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 455 | MimirRulerInstanceHasNoRuleGroups | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 456 | MimirIngestedDataTooFarInTheFuture | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 457 | MimirStoreGatewayTooManyFailedOperations | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 458 | MimirRingMembersMismatch | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 459 | MimirIngesterTsdbWalTruncationFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 460 | MimirStoreGatewayNoSyncedTenants | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 461 | MimirCompactorSkippedBlocks | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 462 | MimirAlertmanagerInitialSyncFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 463 | MimirAlertmanagerInstanceHasNoTenants | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 464 | MimirGossipMembersCountTooHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 465 | MimirGossipMembersCountTooLow | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 466 | MimirGoThreadsTooHighWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 467 | MimirCompactorNeverRunCompactionWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 468 | MimirRequestLatencyHigh | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 469 | MimirInconsistentRuntimeConfig | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 470 | MimirBadRuntimeConfig | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 471 | TempoLiveStoreUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 472 | TempoMetricsGeneratorUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 473 | TempoCompactionsFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 474 | TempoPollsFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 475 | TempoTenantIndexFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 476 | TempoNoTenantIndexBuilders | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 477 | TempoTenantIndexTooOld | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 478 | TempoBlockListRisingQuickly | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 479 | TempoCompactionTooManyOutstandingBlocksCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 480 | TempoDistributorUsageTrackerErrors | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 481 | TempoMetricsGeneratorProcessorUpdatesFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 482 | TempoMetricsGeneratorCollectionsFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 483 | TempoDistributorKafkaProduceFailures | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 484 | TempoLiveStoreAllOwnersLagging | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 485 | TempoLiveStorePartitionLagCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 486 | TempoLiveStorePartitionsUnowned | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 487 | TempoBlockBuilderPartitionLagCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 488 | TempoBackendSchedulerJobsFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 489 | TempoMetricsGeneratorPartitionLagCritical | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 490 | TempoBlockBuildersPartitionsMismatch | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 491 | TempoDistributorUnhealthy | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 492 | TempoCompactionTooManyOutstandingBlocksWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 493 | TempoMetricsGeneratorServiceGraphsDroppingSpans | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 494 | TempoMemcachedErrorsElevated | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 495 | TempoLiveStorePartitionLagWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 496 | TempoBlockBuilderPartitionLagWarning | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 497 | TempoBadOverrides | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 498 | TempoUserConfigurableOverridesReloadFailing | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 499 | ProviderFailedBecauseNet_versionFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| 500 | ProviderFailedBecauseGetGenesisFailed | Prometheus | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |

_...and 733 more. Use --json or --csv-out for the full list._

### Vendor-specific metric names (61)

These names change under OpenTelemetry semantic conventions (and often the attributes and units change with them). A rule copied as-is queries a series that no longer exists.

| # | Alert | Source | Detail |
|---|---|---|---|
| 125 | Cert-managerAbsent | Prometheus | up -> (no equivalent) |
| 160 | ClickhouseNodeDown | Prometheus | up -> (no equivalent) |
| 278 | ContainerHighCpuUtilization | Prometheus | container_cpu_usage_seconds_total -> container.cpu.time |
| 280 | ContainerHighLowChangeCpuUsage | Prometheus | container_cpu_usage_seconds_total -> container.cpu.time |
| 281 | ContainerLowCpuUtilization | Prometheus | container_cpu_usage_seconds_total -> container.cpu.time |
| 282 | ContainerHighMemoryUsage | Prometheus | container_memory_working_set_bytes -> container.memory.working_set |
| 283 | ContainerLowMemoryUsage | Prometheus | container_memory_working_set_bytes -> container.memory.working_set |
| 332 | EtcdInsufficientMembersForQuorum | Prometheus | up -> (no equivalent) |
| 369 | GitlabHighMemoryUsage | Prometheus | process_resident_memory_bytes -> process.memory.usage |
| 378 | GitlabHighHttpErrorRate | Prometheus | http_requests_total -> http.server.request.duration (histogram count) |
| 379 | GitlabHighHttpRequestLatency | Prometheus | http_request_duration_seconds_bucket -> http.server.request.duration |
| 464 | MimirGossipMembersCountTooHigh | Prometheus | up -> (no equivalent) |
| 465 | MimirGossipMembersCountTooLow | Prometheus | up -> (no equivalent) |
| 507 | HadoopNameNodeDown | Prometheus | up -> (no equivalent) |
| 508 | HadoopResourceManagerDown | Prometheus | up -> (no equivalent) |
| 562 | HostHighCpuLoad | Prometheus | node_cpu_seconds_total -> system.cpu.time or system.cpu.utilization |
| 563 | HostCpuStealNoisyNeighbor | Prometheus | node_cpu_seconds_total -> system.cpu.time or system.cpu.utilization |
| 564 | HostCpuHighIowait | Prometheus | node_cpu_seconds_total -> system.cpu.time or system.cpu.utilization |
| 565 | HostCpuLoadSaturation | Prometheus | node_load1 -> system.cpu.load_average.1m/5m/15m; node_cpu_seconds_total -> system.cpu.time or system.cpu.utilization |
| 566 | HostCpuIsUnderutilized | Prometheus | node_cpu_seconds_total -> system.cpu.time or system.cpu.utilization |
| 567 | HostOutOfMemory | Prometheus | node_memory_MemAvailable_bytes -> system.memory.usage or system.memory.utilization; node_memory_MemTotal_bytes -> system.memory.usage or system.memory.utilization |
| 569 | HostMemoryIsUnderutilized | Prometheus | node_memory_MemFree_bytes -> system.memory.usage or system.memory.utilization; node_memory_MemTotal_bytes -> system.memory.usage or system.memory.utilization |
| 570 | HostOutOfDiskSpace | Prometheus | node_filesystem_avail_bytes -> system.filesystem.usage or system.filesystem.utilization; node_filesystem_size_bytes -> system.filesystem.usage or system.filesystem.utilization |
| 572 | HostDiskMayFillIn24Hours | Prometheus | node_filesystem_avail_bytes -> system.filesystem.usage or system.filesystem.utilization |
| 574 | HostUnusualDiskIo | Prometheus | node_disk_io_time_seconds_total -> system.disk.io_time |
| 576 | HostUnusualNetworkThroughputIn | Prometheus | node_network_receive_bytes_total -> system.network.io |
| 577 | HostUnusualNetworkThroughputOut | Prometheus | node_network_transmit_bytes_total -> system.network.io |
| 580 | HostSwapIsFillingUp | Prometheus | node_memory_SwapFree_bytes -> system.memory.usage or system.memory.utilization; node_memory_SwapTotal_bytes -> system.memory.usage or system.memory.utilization |
| 584 | HostContextSwitchingHigh | Prometheus | node_cpu_seconds_total -> system.cpu.time or system.cpu.utilization |
| 595 | HostNetworkReceiveErrors | Prometheus | node_network_receive_errs_total -> system.network.errors / system.network.dropped |
| 596 | HostNetworkTransmitErrors | Prometheus | node_network_transmit_errs_total -> system.network.errors / system.network.dropped |
| 602 | HostRebooted | Prometheus | node_boot_time_seconds -> system.uptime |
| 664 | JvmMemoryFillingUp | Prometheus | jvm_memory_used_bytes -> jvm.memory.used |
| 665 | JvmNon-heapMemoryFillingUp | Prometheus | jvm_memory_used_bytes -> jvm.memory.used |
| 699 | KubernetesContainerOomKiller | Prometheus | kube_pod_container_status_restarts_total -> k8s.container.restarts |
| 825 | NatsServerDown | Prometheus | up -> (no equivalent) |
| 855 | NvidiaDcgmExporterJobMissing | Prometheus | up -> (no equivalent) |
| 856 | NvidiaDcgmExporterUpButNoGpuMetrics | Prometheus | up -> (no equivalent) |
| 880 | OpenstackExporterDown | Prometheus | up -> (no equivalent) |
| 900 | OpentelemetryCollectorDown | Prometheus | up -> (no equivalent) |
| 969 | PrometheusTargetMissing | Prometheus | up -> (no equivalent) |
| 970 | PrometheusAllTargetsMissing | Prometheus | up -> (no equivalent) |
| 971 | PrometheusTargetMissingWithWarmupTime | Prometheus | up -> (no equivalent); node_boot_time_seconds -> system.uptime |
| 973 | PrometheusJobMissing | Prometheus | up -> (no equivalent) |
| 974 | PrometheusAlertmanagerJobMissing | Prometheus | up -> (no equivalent) |
| 1095 | SnmpTargetDown | Prometheus | up -> (no equivalent) |
| 1141 | ThanosCompactorMultipleRunning | Prometheus | up -> (no equivalent) |
| 1146 | ThanosCompactIsDown | Prometheus | up -> (no equivalent) |
| 1147 | ThanosQueryIsDown | Prometheus | up -> (no equivalent) |
| 1148 | ThanosReceiveIsDown | Prometheus | up -> (no equivalent) |
| 1149 | ThanosRuleIsDown | Prometheus | up -> (no equivalent) |
| 1150 | ThanosSidecarIsDown | Prometheus | up -> (no equivalent) |
| 1151 | ThanosStoreIsDown | Prometheus | up -> (no equivalent) |
| 1152 | ThanosBucketReplicateIsDown | Prometheus | up -> (no equivalent) |
| 1153 | ThanosQueryHttpRequestQueryErrorRateHigh | Prometheus | http_requests_total -> http.server.request.duration (histogram count) |
| 1154 | ThanosQueryHttpRequestQueryRangeErrorRateHigh | Prometheus | http_requests_total -> http.server.request.duration (histogram count) |
| 1155 | ThanosQueryInstantLatencyHigh | Prometheus | http_request_duration_seconds_bucket -> http.server.request.duration; http_request_duration_seconds_count -> http.server.request.duration |
| 1156 | ThanosQueryRangeLatencyHigh | Prometheus | http_request_duration_seconds_bucket -> http.server.request.duration; http_request_duration_seconds_count -> http.server.request.duration |
| 1161 | ThanosReceiveNoUpload | Prometheus | up -> (no equivalent) |
| 1162 | ThanosReceiveHttpRequestErrorRateHigh | Prometheus | http_requests_total -> http.server.request.duration (histogram count) |
| 1163 | ThanosReceiveHttpRequestLatencyHigh | Prometheus | http_request_duration_seconds_bucket -> http.server.request.duration; http_request_duration_seconds_count -> http.server.request.duration |

### Label keys that typically get renamed (305)

Filters and groupings on these keys match nothing once resource attributes follow OTel naming. Check how your backend translates them.

| # | Alert | Source | Detail |
|---|---|---|---|
| 2 | ApacheWorkersLoad | Prometheus | instance -> service.instance.id or host.name |
| 48 | CloudwatchApiHighRequestRate | Prometheus | instance -> service.instance.id or host.name; namespace -> k8s.namespace.name |
| 58 | BlackboxProbeLowUptime | Prometheus | job -> service.name |
| 60 | BlackboxProbeSlowHttp | Prometheus | instance -> service.instance.id or host.name |
| 61 | BlackboxProbeSlowPing | Prometheus | instance -> service.instance.id or host.name |
| 67 | CaddyHighHttp4xxErrorRateService | Prometheus | instance -> service.instance.id or host.name |
| 68 | CaddyHighHttp5xxErrorRateService | Prometheus | instance -> service.instance.id or host.name |
| 70 | CassandraNodeDown | Prometheus | service -> service.name; cluster -> k8s.cluster.name; env -> deployment.environment |
| 88 | CassandraConnectionTimeoutsTotal(instaclustr) | Prometheus | instance -> service.instance.id or host.name |
| 90 | CassandraTombstoneDump(instaclustr) | Prometheus | instance -> service.instance.id or host.name |
| 125 | Cert-managerAbsent | Prometheus | job -> service.name |
| 126 | Cert-managerCertificateNotReady | Prometheus | namespace -> k8s.namespace.name |
| 127 | Cert-managerHittingAcmeRateLimits | Prometheus | host -> host.name |
| 128 | Cert-managerCertificateExpiringSoon | Prometheus | namespace -> k8s.namespace.name |
| 129 | CiliumAgentUnreachableNodes | Prometheus | pod -> k8s.pod.name |
| 130 | CiliumAgentUnreachableHealthEndpoints | Prometheus | pod -> k8s.pod.name |
| 132 | CiliumAgentHighDeniedRate | Prometheus | pod -> k8s.pod.name |
| 133 | CiliumAgentConntrackTableFull | Prometheus | pod -> k8s.pod.name |
| 134 | CiliumAgentNatTableFull | Prometheus | pod -> k8s.pod.name |
| 140 | CiliumAgentFailingControllers | Prometheus | pod -> k8s.pod.name |
| 141 | CiliumAgentEndpointFailures | Prometheus | pod -> k8s.pod.name |
| 142 | CiliumAgentEndpointRegenerationFailures | Prometheus | pod -> k8s.pod.name |
| 143 | CiliumAgentEndpointUpdateFailure | Prometheus | pod -> k8s.pod.name |
| 144 | CiliumAgentMapOperationFailures | Prometheus | pod -> k8s.pod.name |
| 146 | CiliumAgentConntrackFailedGarbageCollection | Prometheus | pod -> k8s.pod.name |
| 147 | CiliumAgentHighDropRate | Prometheus | pod -> k8s.pod.name |
| 148 | CiliumAgentPolicyMapPressure | Prometheus | pod -> k8s.pod.name |
| 149 | CiliumAgentPolicyImportErrors | Prometheus | pod -> k8s.pod.name |
| 150 | CiliumAgentPolicyImplementationDelay | Prometheus | pod -> k8s.pod.name |
| 151 | CiliumNode-localHighIdentityAllocation | Prometheus | pod -> k8s.pod.name |
| 155 | CiliumAgentApiErrors | Prometheus | pod -> k8s.pod.name |
| 156 | CiliumHubbleLostEvents | Prometheus | pod -> k8s.pod.name |
| 157 | CiliumHubbleHighDnsErrorRate | Prometheus | pod -> k8s.pod.name |
| 158 | CiliumAgentEndpointCreateFailure | Prometheus | pod -> k8s.pod.name |
| 159 | CiliumAgentKubernetesClientErrors | Prometheus | pod -> k8s.pod.name |
| 160 | ClickhouseNodeDown | Prometheus | job -> service.name |
| 184 | CloudflareHttp5xxErrorRate | Prometheus | zone -> cloud.availability_zone |
| 185 | CloudflareHttp4xxErrorRate | Prometheus | zone -> cloud.availability_zone |
| 186 | CloudflareHighThreatCount | Prometheus | zone -> cloud.availability_zone |
| 187 | CloudflareHighRequestRate | Prometheus | zone -> cloud.availability_zone |
| 191 | CloudnativepgInactiveReplicationSlot | Prometheus | instance -> service.instance.id or host.name |
| 209 | CorednsForwardPluginServfailRateCritical | Prometheus | pod -> k8s.pod.name; instance -> service.instance.id or host.name |
| 211 | CorednsHighQueryLatency | Prometheus | instance -> service.instance.id or host.name; pod -> k8s.pod.name |
| 212 | CorednsServfailErrorRateCritical | Prometheus | pod -> k8s.pod.name; instance -> service.instance.id or host.name; server -> host.name; zone -> cloud.availability_zone |
| 213 | CorednsForwardPluginHighLatency | Prometheus | pod -> k8s.pod.name; instance -> service.instance.id or host.name |
| 214 | CorednsForwardAllUpstreamsBroken | Prometheus | pod -> k8s.pod.name; instance -> service.instance.id or host.name |
| 215 | CorednsServfailErrorRateHigh | Prometheus | pod -> k8s.pod.name; instance -> service.instance.id or host.name; server -> host.name; zone -> cloud.availability_zone |
| 216 | CorednsForwardPluginServfailRateHigh | Prometheus | pod -> k8s.pod.name; instance -> service.instance.id or host.name |
| 217 | CorednsForwardUpstreamHealthcheckFailing | Prometheus | pod -> k8s.pod.name; instance -> service.instance.id or host.name |
| 220 | CortexRulerMissedEvaluations | Prometheus | instance -> service.instance.id or host.name |
| 221 | CortexCompactorHasNotUploadedBlocks | Prometheus | job -> service.name |
| 225 | CortexFrontendQueriesStuck | Prometheus | job -> service.name |
| 226 | CortexRequestErrors | Prometheus | job -> service.name |
| 227 | CortexKvStoreFailure | Prometheus | pod -> k8s.pod.name |
| 228 | CortexQuery-schedulerQueriesStuck | Prometheus | job -> service.name |
| 229 | CortexIngesterHasNotShippedBlocks | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 236 | CortexRulerTooManyFailedPushes | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 278 | ContainerHighCpuUtilization | Prometheus | container -> k8s.container.name; pod -> k8s.pod.name |
| 279 | ContainerHighThrottleRate | Prometheus | container -> k8s.container.name; pod -> k8s.pod.name; namespace -> k8s.namespace.name |
| 280 | ContainerHighLowChangeCpuUsage | Prometheus | instance -> service.instance.id or host.name |
| 281 | ContainerLowCpuUtilization | Prometheus | container -> k8s.container.name; pod -> k8s.pod.name |
| 315 | EnvoyHighDownstreamHttp5xxErrorRate | Prometheus | instance -> service.instance.id or host.name |
| 320 | EnvoyHighDownstreamHttp4xxErrorRate | Prometheus | instance -> service.instance.id or host.name |
| 332 | EtcdInsufficientMembersForQuorum | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 333 | EtcdHighFsyncDurationsCritical | Prometheus | instance -> service.instance.id or host.name |
| 334 | EtcdHighFsyncDurations | Prometheus | instance -> service.instance.id or host.name |
| 335 | EtcdHighCommitDurations | Prometheus | instance -> service.instance.id or host.name |
| 345 | EtcdMemberCommunicationSlow | Prometheus | instance -> service.instance.id or host.name |
| 363 | GitlabGitalyResourceExhausted | Prometheus | job -> service.name |
| 365 | GitlabGitalyHighGrpcErrorRate | Prometheus | job -> service.name |
| 366 | GitlabGitalyHighRpcLatency | Prometheus | job -> service.name |
| 369 | GitlabHighMemoryUsage | Prometheus | job -> service.name |
| 370 | GitlabRubyHeapFragmentation | Prometheus | job -> service.name |
| 375 | GitlabHighFileDescriptorUsage | Prometheus | job -> service.name |
| 387 | GitlabVersionMismatch | Prometheus | version -> service.version |
| 388 | GitlabRubyThreadsSaturated | Prometheus | instance -> service.instance.id or host.name |
| 409 | GrafanaAlloyServiceDown | Prometheus | instance -> service.instance.id or host.name |
| 410 | GrafanaAlloyOpentelemetryExporterFailingToSendData | Prometheus | job -> service.name |
| 411 | GrafanaAlloyOpentelemetryReceiverRefusingData | Prometheus | job -> service.name |
| 412 | GrafanaAlloyUnhealthyComponents | Prometheus | job -> service.name |
| 413 | GrafanaAlloySlowComponentEvaluations | Prometheus | job -> service.name |
| 414 | GrafanaAlloyClusterNotConverging | Prometheus | job -> service.name |
| 417 | MimirRulerMissedEvaluations | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 418 | MimirMemoryMapAreasTooHigh | Prometheus | job -> service.name |
| 421 | MimirIngesterInstanceHasNoTenants | Prometheus | instance -> service.instance.id or host.name |
| 427 | MimirIngesterUnhealthy | Prometheus | job -> service.name |
| 428 | MimirRequestErrors | Prometheus | job -> service.name |
| 429 | MimirSchedulerQueriesStuck | Prometheus | job -> service.name |
| 430 | MimirKvStoreFailure | Prometheus | job -> service.name |
| 438 | MimirBucketIndexNotUpdated | Prometheus | job -> service.name |
| 442 | MimirRulerTooManyFailedPushes | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 443 | MimirRulerTooManyFailedQueries | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 444 | MimirRulerFailedRingCheck | Prometheus | job -> service.name |
| 450 | MimirGoThreadsTooHighCritical | Prometheus | job -> service.name |
| 452 | MimirIngesterTsdbWalCorrupted | Prometheus | job -> service.name |
| 454 | MimirCacheRequestErrors | Prometheus | job -> service.name |
| 455 | MimirRulerInstanceHasNoRuleGroups | Prometheus | instance -> service.instance.id or host.name |
| 456 | MimirIngestedDataTooFarInTheFuture | Prometheus | job -> service.name |
| 457 | MimirStoreGatewayTooManyFailedOperations | Prometheus | job -> service.name |
| 458 | MimirRingMembersMismatch | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 460 | MimirStoreGatewayNoSyncedTenants | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 463 | MimirAlertmanagerInstanceHasNoTenants | Prometheus | instance -> service.instance.id or host.name |
| 464 | MimirGossipMembersCountTooHigh | Prometheus | job -> service.name |
| 465 | MimirGossipMembersCountTooLow | Prometheus | job -> service.name |
| 466 | MimirGoThreadsTooHighWarning | Prometheus | job -> service.name |
| 468 | MimirRequestLatencyHigh | Prometheus | job -> service.name |
| 469 | MimirInconsistentRuntimeConfig | Prometheus | job -> service.name |
| 470 | MimirBadRuntimeConfig | Prometheus | job -> service.name |
| 471 | TempoLiveStoreUnhealthy | Prometheus | job -> service.name |
| 472 | TempoMetricsGeneratorUnhealthy | Prometheus | job -> service.name |
| 473 | TempoCompactionsFailing | Prometheus | job -> service.name |
| 474 | TempoPollsFailing | Prometheus | job -> service.name |
| 475 | TempoTenantIndexFailures | Prometheus | job -> service.name |
| 479 | TempoCompactionTooManyOutstandingBlocksCritical | Prometheus | instance -> service.instance.id or host.name |
| 480 | TempoDistributorUsageTrackerErrors | Prometheus | job -> service.name |
| 481 | TempoMetricsGeneratorProcessorUpdatesFailing | Prometheus | job -> service.name |
| 482 | TempoMetricsGeneratorCollectionsFailing | Prometheus | job -> service.name |
| 483 | TempoDistributorKafkaProduceFailures | Prometheus | job -> service.name |
| 484 | TempoLiveStoreAllOwnersLagging | Prometheus | container -> k8s.container.name; job -> service.name |
| 485 | TempoLiveStorePartitionLagCritical | Prometheus | container -> k8s.container.name |
| 486 | TempoLiveStorePartitionsUnowned | Prometheus | job -> service.name |
| 487 | TempoBlockBuilderPartitionLagCritical | Prometheus | container -> k8s.container.name |
| 488 | TempoBackendSchedulerJobsFailing | Prometheus | job -> service.name |
| 489 | TempoMetricsGeneratorPartitionLagCritical | Prometheus | container -> k8s.container.name |
| 490 | TempoBlockBuildersPartitionsMismatch | Prometheus | job -> service.name |
| 491 | TempoDistributorUnhealthy | Prometheus | job -> service.name |
| 492 | TempoCompactionTooManyOutstandingBlocksWarning | Prometheus | instance -> service.instance.id or host.name |
| 493 | TempoMetricsGeneratorServiceGraphsDroppingSpans | Prometheus | job -> service.name |
| 494 | TempoMemcachedErrorsElevated | Prometheus | job -> service.name |
| 495 | TempoLiveStorePartitionLagWarning | Prometheus | container -> k8s.container.name |
| 496 | TempoBlockBuilderPartitionLagWarning | Prometheus | container -> k8s.container.name |
| 497 | TempoBadOverrides | Prometheus | job -> service.name |
| 498 | TempoUserConfigurableOverridesReloadFailing | Prometheus | job -> service.name |
| 507 | HadoopNameNodeDown | Prometheus | job -> service.name |
| 508 | HadoopResourceManagerDown | Prometheus | job -> service.name |
| 509 | HadoopHdfsMissingBlocks | Prometheus | job -> service.name |
| 510 | HadoopNodeManagerCpuHigh | Prometheus | job -> service.name |
| 511 | HadoopResourceManagerVcoreUsageHigh | Prometheus | job -> service.name |
| 514 | HadoopNodeManagerMemoryHigh | Prometheus | job -> service.name |
| 521 | HadoopHdfsVolumeFailures | Prometheus | job -> service.name |
| 528 | HaproxyHighHttp4xxErrorRateServer | Prometheus | server -> host.name |
| 529 | HaproxyHighHttp5xxErrorRateServer | Prometheus | server -> host.name |
| 530 | HaproxyServerResponseErrors | Prometheus | server -> host.name |
| 545 | HaproxyHighHttp4xxErrorRateServer(v1) | Prometheus | server -> host.name |
| 546 | HaproxyHighHttp5xxErrorRateServer(v1) | Prometheus | server -> host.name |
| 547 | HaproxyServerResponseErrors(v1) | Prometheus | server -> host.name |
| 549 | HaproxyServerConnectionErrors(v1) | Prometheus | server -> host.name |
| 555 | VaultAutopilotUnhealthy | Prometheus | instance -> service.instance.id or host.name |
| 559 | VaultAuditLogWriteFailures | Prometheus | instance -> service.instance.id or host.name |
| 560 | VaultLowResponseSuccessRate | Prometheus | instance -> service.instance.id or host.name |
| 570 | HostOutOfDiskSpace | Prometheus | instance -> service.instance.id or host.name |
| 622 | IstioKubernetesGatewayAvailabilityDrop | Prometheus | namespace -> k8s.namespace.name; instance -> service.instance.id or host.name; pod -> k8s.pod.name |
| 631 | JaegerAgentHttpServerErrors | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 632 | JaegerClientRpcRequestErrors | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 633 | JaegerClientSpansDropped | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 634 | JaegerAgentSpansDropped | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 635 | JaegerCollectorDroppingSpans | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 636 | JaegerSamplingUpdateFailing | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 637 | JaegerThrottlingUpdateFailing | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 638 | JaegerQueryRequestFailures | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 641 | JaegerCollectorSlowSpanPersistence | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 642 | JaegerCassandraWritesFailing | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 643 | JaegerCassandraReadsFailing | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 644 | JaegerStorageCompletelyUnavailable | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 645 | JaegerNoStorageReadsSucceeding | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 646 | JaegerHighStorageErrorRate | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 647 | JaegerSlowStorageOperations | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 648 | JaegerQueryServiceHighErrorRate | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 649 | JaegerQueryServiceSlowResponses | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 650 | JaegerSlowSingleTraceRetrieval | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 651 | JaegerServiceDiscoveryErrors | Prometheus | instance -> service.instance.id or host.name; job -> service.name; namespace -> k8s.namespace.name |
| 656 | JenkinsOutdatedPlugins | Prometheus | instance -> service.instance.id or host.name |
| 664 | JvmMemoryFillingUp | Prometheus | instance -> service.instance.id or host.name |
| 665 | JvmNon-heapMemoryFillingUp | Prometheus | instance -> service.instance.id or host.name |
| 669 | JvmGcTimeTooHigh | Prometheus | instance -> service.instance.id or host.name |
| 679 | KafkaConsumerLag | Prometheus | cluster -> k8s.cluster.name |
| 710 | KubernetesPodNotHealthy | Prometheus | namespace -> k8s.namespace.name; pod -> k8s.pod.name |
| 714 | KubernetesApiServerErrors | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 715 | KubernetesApiClientErrors | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 719 | KubernetesNodeOutOfPodCapacity | Prometheus | node -> k8s.node.name or host.name; instance -> service.instance.id or host.name |
| 725 | KubernetesHpaScaleInability | Prometheus | namespace -> k8s.namespace.name |
| 742 | KubernetesClientCertificateExpiresSoon | Prometheus | job -> service.name |
| 743 | KubernetesClientCertificateExpiresNextWeek | Prometheus | job -> service.name |
| 744 | KyvernoAdmissionReviewSlow(p99>1s) | Prometheus | instance -> service.instance.id or host.name |
| 745 | KyvernoControllerDroppingWork | Prometheus | instance -> service.instance.id or host.name |
| 746 | KyvernoAdmissionReportsDropped | Prometheus | instance -> service.instance.id or host.name |
| 747 | KyvernoCleanupPolicyFailures | Prometheus | instance -> service.instance.id or host.name |
| 748 | KyvernoTtlCleanupFailures | Prometheus | instance -> service.instance.id or host.name |
| 754 | LokiCompactorNotRunningCompaction | Prometheus | cluster -> k8s.cluster.name; namespace -> k8s.namespace.name |
| 755 | LokiRequestErrors | Prometheus | namespace -> k8s.namespace.name; job -> service.name |
| 756 | LokiRequestPanic | Prometheus | namespace -> k8s.namespace.name; job -> service.name |
| 757 | LokiRequestLatency | Prometheus | namespace -> k8s.namespace.name; job -> service.name |
| 758 | LokiProcessTooManyRestarts | Prometheus | job -> service.name |
| 759 | LokiTooManyCompactorsRunning | Prometheus | cluster -> k8s.cluster.name |
| 796 | MongodbReplicaSetHasNoPrimary | Prometheus | job -> service.name |
| 825 | NatsServerDown | Prometheus | job -> service.name |
| 849 | NginxLatencyHigh | Prometheus | host -> host.name; node -> k8s.node.name or host.name |
| 855 | NvidiaDcgmExporterJobMissing | Prometheus | job -> service.name |
| 856 | NvidiaDcgmExporterUpButNoGpuMetrics | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 868 | OpensearchHostCpuUsageHigh | Prometheus | cluster -> k8s.cluster.name; instance -> service.instance.id or host.name; node -> k8s.node.name or host.name |
| 869 | OpensearchProcessCpuUsageHigh | Prometheus | cluster -> k8s.cluster.name; instance -> service.instance.id or host.name; node -> k8s.node.name or host.name |
| 871 | OpensearchDiskHighWatermarkReached | Prometheus | cluster -> k8s.cluster.name; instance -> service.instance.id or host.name; node -> k8s.node.name or host.name |
| 872 | OpensearchDiskLowWatermarkReached | Prometheus | cluster -> k8s.cluster.name; instance -> service.instance.id or host.name; node -> k8s.node.name or host.name |
| 880 | OpenstackExporterDown | Prometheus | job -> service.name |
| 900 | OpentelemetryCollectorDown | Prometheus | job -> service.name |
| 901 | OpentelemetryCollectorHighMemoryUsage | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 909 | OpentelemetryCollectorExporterQueueNearlyFull | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 930 | Php-fpmMax-childrenReached | Prometheus | instance -> service.instance.id or host.name |
| 931 | Php-fpmListenQueueSaturation | Prometheus | instance -> service.instance.id or host.name |
| 932 | Php-fpmBusyProcessRatioHigh | Prometheus | instance -> service.instance.id or host.name |
| 933 | Php-fpmSlowRequestsRatio | Prometheus | instance -> service.instance.id or host.name |
| 941 | PostgresqlTooManyLocksAcquired | Prometheus | instance -> service.instance.id or host.name |
| 942 | PostgresqlMaxConnectionsReached | Prometheus | instance -> service.instance.id or host.name; job -> service.name; server -> host.name |
| 943 | PostgresqlTooManyConnections | Prometheus | instance -> service.instance.id or host.name; job -> service.name; server -> host.name |
| 950 | PostgresqlHighRollbackRate | Prometheus | namespace -> k8s.namespace.name; instance -> service.instance.id or host.name |
| 957 | PostgresqlSslCompressionActive | Prometheus | instance -> service.instance.id or host.name |
| 969 | PrometheusTargetMissing | Prometheus | job -> service.name |
| 970 | PrometheusAllTargetsMissing | Prometheus | job -> service.name |
| 971 | PrometheusTargetMissingWithWarmupTime | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 973 | PrometheusJobMissing | Prometheus | job -> service.name |
| 974 | PrometheusAlertmanagerJobMissing | Prometheus | job -> service.name |
| 991 | PrometheusTooManyRestarts | Prometheus | job -> service.name |
| 994 | PrometheusTargetScrapingSlow | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 1005 | PromtailRequestErrors | Prometheus | namespace -> k8s.namespace.name; job -> service.name; instance -> service.instance.id or host.name |
| 1006 | PromtailRequestLatency | Prometheus | namespace -> k8s.namespace.name; job -> service.name |
| 1021 | PulsarReadOnlyBookies | Prometheus | pod -> k8s.pod.name |
| 1060 | RedisDisconnectedSlaves | Prometheus | instance -> service.instance.id or host.name; job -> service.name |
| 1066 | RedisOutOfConfiguredMaxmemory | Prometheus | instance -> service.instance.id or host.name |
| 1079 | SmartDeviceTemperatureCritical | Prometheus | instance -> service.instance.id or host.name |
| 1080 | SmartDeviceTemperatureOverTripValue | Prometheus | instance -> service.instance.id or host.name |
| 1081 | SmartDeviceTemperatureWarning | Prometheus | instance -> service.instance.id or host.name |
| 1082 | SmartDeviceTemperatureNearingTripValue | Prometheus | instance -> service.instance.id or host.name |
| 1086 | SmartDeviceInterfaceSpeedBelowMaximum | Prometheus | instance -> service.instance.id or host.name |
| 1090 | SipExporterKernelSocketDropsHigh | Prometheus | instance -> service.instance.id or host.name |
| 1091 | SipExporterSessionEstablishmentRatioDegraded | Prometheus | instance -> service.instance.id or host.name |
| 1092 | SipExporterRtpPacketLossHigh | Prometheus | instance -> service.instance.id or host.name |
| 1093 | SipExporterDialogsMissingRtpHigh | Prometheus | instance -> service.instance.id or host.name |
| 1094 | SipExporterOne-wayRtpHigh | Prometheus | instance -> service.instance.id or host.name |
| 1095 | SnmpTargetDown | Prometheus | job -> service.name |
| 1096 | SnmpInterfaceDown | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1097 | SnmpInterfaceHighBandwidthUsageInbound | Prometheus | job -> service.name |
| 1098 | SnmpInterfaceHighBandwidthUsageOutbound | Prometheus | job -> service.name |
| 1099 | SnmpInterfaceHighInboundErrorRate | Prometheus | job -> service.name |
| 1100 | SnmpInterfaceHighOutboundErrorRate | Prometheus | job -> service.name |
| 1122 | SpinnakerHighApiErrorRate | Prometheus | instance -> service.instance.id or host.name |
| 1124 | SpinnakerClouddriverHighErrorRate | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1139 | ThanosBucketReplicateErrorRate | Prometheus | job -> service.name |
| 1140 | ThanosBucketReplicateRunLatency | Prometheus | job -> service.name |
| 1141 | ThanosCompactorMultipleRunning | Prometheus | job -> service.name |
| 1143 | ThanosCompactorHighCompactionFailures | Prometheus | job -> service.name |
| 1144 | ThanosCompactBucketHighOperationFailures | Prometheus | job -> service.name |
| 1145 | ThanosCompactHasNotRun | Prometheus | job -> service.name |
| 1146 | ThanosCompactIsDown | Prometheus | job -> service.name |
| 1147 | ThanosQueryIsDown | Prometheus | job -> service.name |
| 1148 | ThanosReceiveIsDown | Prometheus | job -> service.name |
| 1149 | ThanosRuleIsDown | Prometheus | job -> service.name |
| 1150 | ThanosSidecarIsDown | Prometheus | job -> service.name |
| 1151 | ThanosStoreIsDown | Prometheus | job -> service.name |
| 1152 | ThanosBucketReplicateIsDown | Prometheus | job -> service.name |
| 1153 | ThanosQueryHttpRequestQueryErrorRateHigh | Prometheus | job -> service.name |
| 1154 | ThanosQueryHttpRequestQueryRangeErrorRateHigh | Prometheus | job -> service.name |
| 1155 | ThanosQueryInstantLatencyHigh | Prometheus | job -> service.name |
| 1156 | ThanosQueryRangeLatencyHigh | Prometheus | job -> service.name |
| 1157 | ThanosQueryGrpcServerErrorRate | Prometheus | job -> service.name |
| 1158 | ThanosQueryGrpcClientErrorRate | Prometheus | job -> service.name |
| 1159 | ThanosQueryHighDNSFailures | Prometheus | job -> service.name |
| 1161 | ThanosReceiveNoUpload | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1162 | ThanosReceiveHttpRequestErrorRateHigh | Prometheus | job -> service.name |
| 1163 | ThanosReceiveHttpRequestLatencyHigh | Prometheus | job -> service.name |
| 1164 | ThanosReceiveHighReplicationFailures | Prometheus | job -> service.name |
| 1165 | ThanosReceiveHighHashringFileRefreshFailures | Prometheus | job -> service.name |
| 1166 | ThanosReceiveLimitsHighMetaMonitoringQueriesFailureRate | Prometheus | job -> service.name |
| 1167 | ThanosReceiveTenantLimitedByHeadSeries | Prometheus | job -> service.name |
| 1168 | ThanosReceiveHighForwardRequestFailures | Prometheus | job -> service.name |
| 1169 | ThanosReceiveConfigReloadFailure | Prometheus | job -> service.name |
| 1170 | ThanosReceiveLimitsConfigReloadFailure | Prometheus | job -> service.name |
| 1171 | ThanosRuleQueueIsDroppingAlerts | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1172 | ThanosRuleSenderIsFailingAlerts | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1173 | ThanosRuleHighRuleEvaluationFailures | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1174 | ThanosNoRuleEvaluations | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1175 | ThanosRuleRuleEvaluationLatencyHigh | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1176 | ThanosRuleGrpcErrorRate | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1177 | ThanosRuleQueryHighDNSFailures | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1178 | ThanosRuleAlertmanagerHighDNSFailures | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1179 | ThanosRuleHighRuleEvaluationWarnings | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1180 | ThanosRuleNoEvaluationFor10Intervals | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1181 | ThanosRuleConfigReloadFailure | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1182 | ThanosSidecarNoConnectionToStartedPrometheus | Prometheus | namespace -> k8s.namespace.name; pod -> k8s.pod.name |
| 1183 | ThanosSidecarBucketOperationsFailed | Prometheus | job -> service.name; instance -> service.instance.id or host.name |
| 1184 | ThanosStoreGrpcErrorRate | Prometheus | job -> service.name |
| 1185 | ThanosStoreSeriesGateLatencyHigh | Prometheus | job -> service.name |
| 1186 | ThanosStoreBucketHighOperationFailures | Prometheus | job -> service.name |
| 1187 | ThanosStoreObjstoreOperationLatencyHigh | Prometheus | job -> service.name |
| 1191 | TraefikServiceDown | Prometheus | service -> service.name |
| 1192 | TraefikHighHttp4xxErrorRateService | Prometheus | service -> service.name |
| 1193 | TraefikHighHttp5xxErrorRateService | Prometheus | service -> service.name |
| 1194 | TraefikCertificateExpiringImminently | Prometheus | instance -> service.instance.id or host.name |
| 1195 | TraefikConfigReloadFailure | Prometheus | job -> service.name |
| 1196 | TraefikCertificateExpiringSoon | Prometheus | instance -> service.instance.id or host.name |
| 1206 | VllmRequestsPreempted | Prometheus | instance -> service.instance.id or host.name |
| 1207 | VllmRequestsQueueing | Prometheus | instance -> service.instance.id or host.name |
| 1208 | VllmRequestErrors | Prometheus | instance -> service.instance.id or host.name |
| 1209 | VllmHighTimeToFirstToken | Prometheus | instance -> service.instance.id or host.name |
| 1210 | VllmHighAbortRatio | Prometheus | instance -> service.instance.id or host.name |
| 1215 | WindowsServerCpuUsage | Prometheus | instance -> service.instance.id or host.name |

### Unit-sensitive threshold (163)

The number is only right in the unit it was written for. OTel uses seconds, bytes and 0-1 ratios; legacy tools often use milliseconds, megabytes and percent.

| # | Alert | Source | Detail |
|---|---|---|---|
| 2 | ApacheWorkersLoad | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 12 | FlinkCheckpointDurationHigh | Prometheus | converts units inside the query (/1000); keep the same conversion or rescale the threshold |
| 36 | ArgocdHighGrpcErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 45 | AwsAlbHigh5xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 52 | AwsLambdaHighErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 58 | BlackboxProbeLowUptime | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 67 | CaddyHighHttp4xxErrorRateService | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 68 | CaddyHighHttp5xxErrorRateService | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 99 | CephOsdDown(>=10%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 165 | ClickhouseMemoryUsageCritical | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 166 | ClickhouseMemoryUsageWarning | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 167 | ClickhouseDiskSpaceCriticalOnDefault | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 168 | ClickhouseDiskSpaceLowOnDefault | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 170 | ClickhouseHighNetworkUsage | Prometheus | converts units inside the query (*1024); keep the same conversion or rescale the threshold |
| 180 | ClickhouseDiskSpaceLowOnBackups | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 184 | CloudflareHttp5xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 185 | CloudflareHttp4xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 198 | ClusterAutoscalerNodeCountNearMaximum(>80%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 245 | CouchdbOpenDatabasesCritical | Prometheus | converts units inside the query (*1000); keep the same conversion or rescale the threshold |
| 274 | DigitaloceanDropletLimitApproaching | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 275 | DigitaloceanMonthlySpendHigh | Prometheus | converts units inside the query (/1024); keep the same conversion or rescale the threshold |
| 278 | ContainerHighCpuUtilization | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 279 | ContainerHighThrottleRate | Prometheus | converts units inside the query (/100); keep the same conversion or rescale the threshold |
| 280 | ContainerHighLowChangeCpuUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 281 | ContainerLowCpuUtilization | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 282 | ContainerHighMemoryUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 283 | ContainerLowMemoryUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 284 | ContainerVolumeUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 293 | ElasticsearchHeapUsageTooHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 294 | ElasticsearchHeapUsageWarning | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 295 | ElasticsearchDiskOutOfSpace | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 296 | ElasticsearchDiskSpaceLow | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 307 | ElasticsearchHighThreadPoolRejectionRatio | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 312 | EnvoyHighMemoryUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 315 | EnvoyHighDownstreamHttp5xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 317 | EnvoyHighClusterUpstream5xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 320 | EnvoyHighDownstreamHttp4xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 321 | EnvoyClusterMembershipDegraded | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 323 | EnvoyHighClusterUpstreamRequestTimeoutRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 326 | EnvoyHighClusterUpstream4xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 348 | EtcdDatabaseQuotaLowSpace | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 360 | FreeswitchSessionsCritical | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 361 | FreeswitchSessionsWarning | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 363 | GitlabGitalyResourceExhausted | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 365 | GitlabGitalyHighGrpcErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 372 | GitlabDatabaseConnectionPoolSaturation | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 375 | GitlabHighFileDescriptorUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 376 | GitlabPumaHighThreadPoolUtilization | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 378 | GitlabHighHttpErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 391 | GitlabWorkhorseHighErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 395 | GoMemoryUsageHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 418 | MimirMemoryMapAreasTooHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 419 | MimirIngesterReachingSeriesLimitCritical | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 420 | MimirIngesterReachingTenantsLimitCritical | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 422 | MimirIngesterReachingSeriesLimitWarning | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 423 | MimirIngesterReachingTenantsLimitWarning | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 426 | MimirReachingTcpConnectionsLimit | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 431 | MimirDistributorInflightRequestsHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 454 | MimirCacheRequestErrors | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 478 | TempoBlockListRisingQuickly | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 526 | HaproxyHighHttp4xxErrorRateBackend | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 527 | HaproxyHighHttp5xxErrorRateBackend | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 528 | HaproxyHighHttp4xxErrorRateServer | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 529 | HaproxyHighHttp5xxErrorRateServer | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 530 | HaproxyServerResponseErrors | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 533 | HaproxyBackendMaxActiveSession>80% | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 543 | HaproxyHighHttp4xxErrorRateBackend(v1) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 544 | HaproxyHighHttp5xxErrorRateBackend(v1) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 545 | HaproxyHighHttp4xxErrorRateServer(v1) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 546 | HaproxyHighHttp5xxErrorRateServer(v1) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 547 | HaproxyServerResponseErrors(v1) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 550 | HaproxyBackendMaxActiveSession | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 560 | VaultLowResponseSuccessRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 563 | HostCpuStealNoisyNeighbor | Prometheus | threshold 10 is a percentage; OTel *.utilization metrics are 0-1 ratios (0.1); converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 579 | HostFileDescriptorsLimitCritical | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 580 | HostSwapIsFillingUp | Prometheus | threshold 0 is a percentage; OTel *.utilization metrics are 0-1 ratios (0); converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 581 | HostFileDescriptorsLimitWarning | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 623 | IstioPilotHighPushErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 627 | IstioHigh4xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 628 | IstioHigh5xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 664 | JvmMemoryFillingUp | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 665 | JvmNon-heapMemoryFillingUp | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 667 | JvmFileDescriptorsExhaustion | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 672 | JvmDirectBufferPoolFillingUp | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 682 | KarpenterNodepoolNearItsLimit(>80%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 693 | KeycloakHighLoginFailureRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 694 | KeycloakHighTokenRefreshErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 695 | KeycloakHighCode-to-tokenExchangeErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 696 | KeycloakHighRegistrationFailureRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 703 | KubernetesVolumeOutOfDiskSpace | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 714 | KubernetesApiServerErrors | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 715 | KubernetesApiClientErrors | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 719 | KubernetesNodeOutOfPodCapacity | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 732 | KubernetesDaemonsetRolloutStuck | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 750 | LinkerdHighErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 772 | MemcachedMemoryUsageHigh(>90%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 773 | MemcachedConnectionLimitApproaching(>95%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 774 | MemcachedConnectionLimitApproaching(>80%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 777 | MemcachedLowCacheHitRate(<80%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 783 | MinioDiskSpaceUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 786 | MongodbTooManyConnections(dcu) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 798 | MongodbTooManyConnections(percona) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 800 | MongodbReplicationLag(percona) | Prometheus | converts units inside the query (/1000); keep the same conversion or rescale the threshold |
| 801 | MongodbNumberCursorsOpen(percona) | Prometheus | converts units inside the query (*1000); keep the same conversion or rescale the threshold |
| 810 | MysqlTooManyConnections(>80%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 811 | MysqlHighPreparedStatementsUtilization(>80%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 812 | MysqlHighThreadsRunning | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 818 | MysqlTooManyOpenFiles | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 827 | NatsHighMemoryUsage | Prometheus | converts units inside the query (*1024); keep the same conversion or rescale the threshold |
| 847 | NginxHighHttp4xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 848 | NginxHighHttp5xxErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 866 | OpenebsLvmVolumeGroupCapacityHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 871 | OpensearchDiskHighWatermarkReached | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 872 | OpensearchDiskLowWatermarkReached | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 879 | OpensearchHighBulkRejectionRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 918 | OracleDbSessionsReachingLimit(>85%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 919 | OracleDbProcessesReachingLimit(>85%) | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 920 | OracleDbHighUserRollbacks | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 932 | Php-fpmBusyProcessRatioHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 960 | ProcessExporterHighCpuUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 988 | PrometheusErrorSendingAlertsToAnyAlertmanager | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 998 | PrometheusErrorSendingAlertsToAlertmanager | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1011 | PveHighCpuUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1012 | PveHighMemoryUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1013 | PveStorageAlmostFull | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1014 | PveStorageFillingUp | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1019 | PulsarTopicVeryLargeBacklogStorageSize | Prometheus | converts units inside the query (*1024); keep the same conversion or rescale the threshold |
| 1025 | PulsarTopicLargeBacklogStorageSize | Prometheus | converts units inside the query (*1024); keep the same conversion or rescale the threshold |
| 1030 | PythonFileDescriptorsExhaustion | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1035 | RabbitmqOutOfMemory | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1045 | RabbitmqMemoryHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1048 | RabbitmqFileDescriptorsUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1065 | RedisOutOfSystemMemory | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1066 | RedisOutOfConfiguredMaxmemory | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1068 | RedisTooManyConnections | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1101 | SnmpDeviceRestarted | Prometheus | converts units inside the query (/100); keep the same conversion or rescale the threshold |
| 1139 | ThanosBucketReplicateErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1143 | ThanosCompactorHighCompactionFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1144 | ThanosCompactBucketHighOperationFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1153 | ThanosQueryHttpRequestQueryErrorRateHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1154 | ThanosQueryHttpRequestQueryRangeErrorRateHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1157 | ThanosQueryGrpcServerErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1158 | ThanosQueryGrpcClientErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1159 | ThanosQueryHighDNSFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1162 | ThanosReceiveHttpRequestErrorRateHigh | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1164 | ThanosReceiveHighReplicationFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1166 | ThanosReceiveLimitsHighMetaMonitoringQueriesFailureRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1168 | ThanosReceiveHighForwardRequestFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1173 | ThanosRuleHighRuleEvaluationFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1176 | ThanosRuleGrpcErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1177 | ThanosRuleQueryHighDNSFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1178 | ThanosRuleAlertmanagerHighDNSFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1184 | ThanosStoreGrpcErrorRate | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1186 | ThanosStoreBucketHighOperationFailures | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1189 | TraefikHighHttp4xxErrorRateBackend | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1190 | TraefikHighHttp5xxErrorRateBackend | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1192 | TraefikHighHttp4xxErrorRateService | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1193 | TraefikHighHttp5xxErrorRateService | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1211 | VirtualMachineMemoryCritical | Prometheus | converts units inside the query (/100); keep the same conversion or rescale the threshold |
| 1212 | VirtualMachineMemoryWarning | Prometheus | converts units inside the query (/100); keep the same conversion or rescale the threshold |
| 1215 | WindowsServerCpuUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1216 | WindowsServerMemoryUsage | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |
| 1228 | ZfsPoolOutOfSpace | Prometheus | converts units inside the query (*100); keep the same conversion or rescale the threshold |

### No-data handling (330)

What happens when the data stops is exactly what changes during a migration: renamed metrics look like missing data.

| # | Alert | Source | Detail |
|---|---|---|---|
| 2 | ApacheWorkersLoad | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 48 | CloudwatchApiHighRequestRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 58 | BlackboxProbeLowUptime | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 60 | BlackboxProbeSlowHttp | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 61 | BlackboxProbeSlowPing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 67 | CaddyHighHttp4xxErrorRateService | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 68 | CaddyHighHttp5xxErrorRateService | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 70 | CassandraNodeDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 88 | CassandraConnectionTimeoutsTotal(instaclustr) | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 90 | CassandraTombstoneDump(instaclustr) | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 125 | Cert-managerAbsent | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 126 | Cert-managerCertificateNotReady | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 127 | Cert-managerHittingAcmeRateLimits | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 128 | Cert-managerCertificateExpiringSoon | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 129 | CiliumAgentUnreachableNodes | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 130 | CiliumAgentUnreachableHealthEndpoints | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 132 | CiliumAgentHighDeniedRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 133 | CiliumAgentConntrackTableFull | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 134 | CiliumAgentNatTableFull | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 140 | CiliumAgentFailingControllers | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 141 | CiliumAgentEndpointFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 142 | CiliumAgentEndpointRegenerationFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 143 | CiliumAgentEndpointUpdateFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 144 | CiliumAgentMapOperationFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 146 | CiliumAgentConntrackFailedGarbageCollection | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 147 | CiliumAgentHighDropRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 148 | CiliumAgentPolicyMapPressure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 149 | CiliumAgentPolicyImportErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 150 | CiliumAgentPolicyImplementationDelay | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 151 | CiliumNode-localHighIdentityAllocation | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 155 | CiliumAgentApiErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 156 | CiliumHubbleLostEvents | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 157 | CiliumHubbleHighDnsErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 158 | CiliumAgentEndpointCreateFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 159 | CiliumAgentKubernetesClientErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 160 | ClickhouseNodeDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 184 | CloudflareHttp5xxErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 185 | CloudflareHttp4xxErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 186 | CloudflareHighThreatCount | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 187 | CloudflareHighRequestRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 191 | CloudnativepgInactiveReplicationSlot | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 209 | CorednsForwardPluginServfailRateCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 211 | CorednsHighQueryLatency | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 212 | CorednsServfailErrorRateCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 213 | CorednsForwardPluginHighLatency | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 214 | CorednsForwardAllUpstreamsBroken | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 215 | CorednsServfailErrorRateHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 216 | CorednsForwardPluginServfailRateHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 217 | CorednsForwardUpstreamHealthcheckFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 220 | CortexRulerMissedEvaluations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 221 | CortexCompactorHasNotUploadedBlocks | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 225 | CortexFrontendQueriesStuck | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 226 | CortexRequestErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 227 | CortexKvStoreFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 228 | CortexQuery-schedulerQueriesStuck | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 229 | CortexIngesterHasNotShippedBlocks | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 236 | CortexRulerTooManyFailedPushes | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 277 | ContainerAbsent | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 278 | ContainerHighCpuUtilization | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 279 | ContainerHighThrottleRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 280 | ContainerHighLowChangeCpuUsage | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 281 | ContainerLowCpuUtilization | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 282 | ContainerHighMemoryUsage | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 283 | ContainerLowMemoryUsage | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 286 | EbpfExporterNoEnabledConfigs | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 315 | EnvoyHighDownstreamHttp5xxErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 320 | EnvoyHighDownstreamHttp4xxErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 332 | EtcdInsufficientMembersForQuorum | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 333 | EtcdHighFsyncDurationsCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 334 | EtcdHighFsyncDurations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 335 | EtcdHighCommitDurations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 345 | EtcdMemberCommunicationSlow | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 363 | GitlabGitalyResourceExhausted | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 365 | GitlabGitalyHighGrpcErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 366 | GitlabGitalyHighRpcLatency | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 369 | GitlabHighMemoryUsage | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 370 | GitlabRubyHeapFragmentation | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 375 | GitlabHighFileDescriptorUsage | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 378 | GitlabHighHttpErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 379 | GitlabHighHttpRequestLatency | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 387 | GitlabVersionMismatch | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 388 | GitlabRubyThreadsSaturated | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 409 | GrafanaAlloyServiceDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 410 | GrafanaAlloyOpentelemetryExporterFailingToSendData | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 411 | GrafanaAlloyOpentelemetryReceiverRefusingData | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 412 | GrafanaAlloyUnhealthyComponents | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 413 | GrafanaAlloySlowComponentEvaluations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 414 | GrafanaAlloyClusterNotConverging | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 417 | MimirRulerMissedEvaluations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 418 | MimirMemoryMapAreasTooHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 421 | MimirIngesterInstanceHasNoTenants | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 427 | MimirIngesterUnhealthy | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 428 | MimirRequestErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 429 | MimirSchedulerQueriesStuck | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 430 | MimirKvStoreFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 438 | MimirBucketIndexNotUpdated | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 442 | MimirRulerTooManyFailedPushes | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 443 | MimirRulerTooManyFailedQueries | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 444 | MimirRulerFailedRingCheck | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 450 | MimirGoThreadsTooHighCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 452 | MimirIngesterTsdbWalCorrupted | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 454 | MimirCacheRequestErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 455 | MimirRulerInstanceHasNoRuleGroups | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 456 | MimirIngestedDataTooFarInTheFuture | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 457 | MimirStoreGatewayTooManyFailedOperations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 458 | MimirRingMembersMismatch | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 460 | MimirStoreGatewayNoSyncedTenants | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 463 | MimirAlertmanagerInstanceHasNoTenants | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 464 | MimirGossipMembersCountTooHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 465 | MimirGossipMembersCountTooLow | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 466 | MimirGoThreadsTooHighWarning | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 468 | MimirRequestLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 469 | MimirInconsistentRuntimeConfig | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 470 | MimirBadRuntimeConfig | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 471 | TempoLiveStoreUnhealthy | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 472 | TempoMetricsGeneratorUnhealthy | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 473 | TempoCompactionsFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 474 | TempoPollsFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 475 | TempoTenantIndexFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 479 | TempoCompactionTooManyOutstandingBlocksCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 480 | TempoDistributorUsageTrackerErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 481 | TempoMetricsGeneratorProcessorUpdatesFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 482 | TempoMetricsGeneratorCollectionsFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 483 | TempoDistributorKafkaProduceFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 484 | TempoLiveStoreAllOwnersLagging | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 485 | TempoLiveStorePartitionLagCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 486 | TempoLiveStorePartitionsUnowned | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 487 | TempoBlockBuilderPartitionLagCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 488 | TempoBackendSchedulerJobsFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 489 | TempoMetricsGeneratorPartitionLagCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 490 | TempoBlockBuildersPartitionsMismatch | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 491 | TempoDistributorUnhealthy | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 492 | TempoCompactionTooManyOutstandingBlocksWarning | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 493 | TempoMetricsGeneratorServiceGraphsDroppingSpans | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 494 | TempoMemcachedErrorsElevated | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 495 | TempoLiveStorePartitionLagWarning | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 496 | TempoBlockBuilderPartitionLagWarning | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 497 | TempoBadOverrides | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 498 | TempoUserConfigurableOverridesReloadFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 507 | HadoopNameNodeDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 508 | HadoopResourceManagerDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 509 | HadoopHdfsMissingBlocks | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 510 | HadoopNodeManagerCpuHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 511 | HadoopResourceManagerVcoreUsageHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 514 | HadoopNodeManagerMemoryHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 521 | HadoopHdfsVolumeFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 528 | HaproxyHighHttp4xxErrorRateServer | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 529 | HaproxyHighHttp5xxErrorRateServer | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 530 | HaproxyServerResponseErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 545 | HaproxyHighHttp4xxErrorRateServer(v1) | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 546 | HaproxyHighHttp5xxErrorRateServer(v1) | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 547 | HaproxyServerResponseErrors(v1) | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 549 | HaproxyServerConnectionErrors(v1) | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 555 | VaultAutopilotUnhealthy | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 559 | VaultAuditLogWriteFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 560 | VaultLowResponseSuccessRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 562 | HostHighCpuLoad | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 563 | HostCpuStealNoisyNeighbor | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 564 | HostCpuHighIowait | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 565 | HostCpuLoadSaturation | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 566 | HostCpuIsUnderutilized | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 567 | HostOutOfMemory | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 569 | HostMemoryIsUnderutilized | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 570 | HostOutOfDiskSpace | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 572 | HostDiskMayFillIn24Hours | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 574 | HostUnusualDiskIo | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 576 | HostUnusualNetworkThroughputIn | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 577 | HostUnusualNetworkThroughputOut | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 580 | HostSwapIsFillingUp | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 584 | HostContextSwitchingHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 595 | HostNetworkReceiveErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 596 | HostNetworkTransmitErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 602 | HostRebooted | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 620 | IstioControlPlaneComponentDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 622 | IstioKubernetesGatewayAvailabilityDrop | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 631 | JaegerAgentHttpServerErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 632 | JaegerClientRpcRequestErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 633 | JaegerClientSpansDropped | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 634 | JaegerAgentSpansDropped | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 635 | JaegerCollectorDroppingSpans | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 636 | JaegerSamplingUpdateFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 637 | JaegerThrottlingUpdateFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 638 | JaegerQueryRequestFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 641 | JaegerCollectorSlowSpanPersistence | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 642 | JaegerCassandraWritesFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 643 | JaegerCassandraReadsFailing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 644 | JaegerStorageCompletelyUnavailable | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 645 | JaegerNoStorageReadsSucceeding | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 646 | JaegerHighStorageErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 647 | JaegerSlowStorageOperations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 648 | JaegerQueryServiceHighErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 649 | JaegerQueryServiceSlowResponses | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 650 | JaegerSlowSingleTraceRetrieval | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 651 | JaegerServiceDiscoveryErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 656 | JenkinsOutdatedPlugins | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 664 | JvmMemoryFillingUp | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 665 | JvmNon-heapMemoryFillingUp | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 669 | JvmGcTimeTooHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 679 | KafkaConsumerLag | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 699 | KubernetesContainerOomKiller | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 700 | KubernetesCronjobTooLong | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 710 | KubernetesPodNotHealthy | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 714 | KubernetesApiServerErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 715 | KubernetesApiClientErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 719 | KubernetesNodeOutOfPodCapacity | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 725 | KubernetesHpaScaleInability | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 742 | KubernetesClientCertificateExpiresSoon | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 743 | KubernetesClientCertificateExpiresNextWeek | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 744 | KyvernoAdmissionReviewSlow(p99>1s) | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 745 | KyvernoControllerDroppingWork | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 746 | KyvernoAdmissionReportsDropped | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 747 | KyvernoCleanupPolicyFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 748 | KyvernoTtlCleanupFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 754 | LokiCompactorNotRunningCompaction | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 755 | LokiRequestErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 756 | LokiRequestPanic | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 757 | LokiRequestLatency | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 758 | LokiProcessTooManyRestarts | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 759 | LokiTooManyCompactorsRunning | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 796 | MongodbReplicaSetHasNoPrimary | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 825 | NatsServerDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 849 | NginxLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 855 | NvidiaDcgmExporterJobMissing | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 856 | NvidiaDcgmExporterUpButNoGpuMetrics | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 868 | OpensearchHostCpuUsageHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 869 | OpensearchProcessCpuUsageHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 871 | OpensearchDiskHighWatermarkReached | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 872 | OpensearchDiskLowWatermarkReached | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 880 | OpenstackExporterDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 900 | OpentelemetryCollectorDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 901 | OpentelemetryCollectorHighMemoryUsage | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 909 | OpentelemetryCollectorExporterQueueNearlyFull | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 930 | Php-fpmMax-childrenReached | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 931 | Php-fpmListenQueueSaturation | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 932 | Php-fpmBusyProcessRatioHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 933 | Php-fpmSlowRequestsRatio | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 941 | PostgresqlTooManyLocksAcquired | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 942 | PostgresqlMaxConnectionsReached | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 943 | PostgresqlTooManyConnections | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 950 | PostgresqlHighRollbackRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 957 | PostgresqlSslCompressionActive | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 969 | PrometheusTargetMissing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 970 | PrometheusAllTargetsMissing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 971 | PrometheusTargetMissingWithWarmupTime | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 973 | PrometheusJobMissing | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 974 | PrometheusAlertmanagerJobMissing | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 991 | PrometheusTooManyRestarts | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 994 | PrometheusTargetScrapingSlow | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1005 | PromtailRequestErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1006 | PromtailRequestLatency | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1021 | PulsarReadOnlyBookies | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1060 | RedisDisconnectedSlaves | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1066 | RedisOutOfConfiguredMaxmemory | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1079 | SmartDeviceTemperatureCritical | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1080 | SmartDeviceTemperatureOverTripValue | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1081 | SmartDeviceTemperatureWarning | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1082 | SmartDeviceTemperatureNearingTripValue | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1086 | SmartDeviceInterfaceSpeedBelowMaximum | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1090 | SipExporterKernelSocketDropsHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1091 | SipExporterSessionEstablishmentRatioDegraded | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1092 | SipExporterRtpPacketLossHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1093 | SipExporterDialogsMissingRtpHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1094 | SipExporterOne-wayRtpHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1095 | SnmpTargetDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1096 | SnmpInterfaceDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1097 | SnmpInterfaceHighBandwidthUsageInbound | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1098 | SnmpInterfaceHighBandwidthUsageOutbound | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1099 | SnmpInterfaceHighInboundErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1100 | SnmpInterfaceHighOutboundErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1122 | SpinnakerHighApiErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1124 | SpinnakerClouddriverHighErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1139 | ThanosBucketReplicateErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1140 | ThanosBucketReplicateRunLatency | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1141 | ThanosCompactorMultipleRunning | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1143 | ThanosCompactorHighCompactionFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1144 | ThanosCompactBucketHighOperationFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1145 | ThanosCompactHasNotRun | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1146 | ThanosCompactIsDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 1147 | ThanosQueryIsDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 1148 | ThanosReceiveIsDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 1149 | ThanosRuleIsDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 1150 | ThanosSidecarIsDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 1151 | ThanosStoreIsDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 1152 | ThanosBucketReplicateIsDown | Prometheus | alerts when data stops (absent() guard). Expect it to fire during cutover gaps and whenever metric or label names change; plan silences for the parallel run and confirm the new rule still alerts on missing data |
| 1153 | ThanosQueryHttpRequestQueryErrorRateHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1154 | ThanosQueryHttpRequestQueryRangeErrorRateHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1155 | ThanosQueryInstantLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1156 | ThanosQueryRangeLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1157 | ThanosQueryGrpcServerErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1158 | ThanosQueryGrpcClientErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1159 | ThanosQueryHighDNSFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1161 | ThanosReceiveNoUpload | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1162 | ThanosReceiveHttpRequestErrorRateHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1163 | ThanosReceiveHttpRequestLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1164 | ThanosReceiveHighReplicationFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1165 | ThanosReceiveHighHashringFileRefreshFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1166 | ThanosReceiveLimitsHighMetaMonitoringQueriesFailureRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1167 | ThanosReceiveTenantLimitedByHeadSeries | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1168 | ThanosReceiveHighForwardRequestFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1169 | ThanosReceiveConfigReloadFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1170 | ThanosReceiveLimitsConfigReloadFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1171 | ThanosRuleQueueIsDroppingAlerts | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1172 | ThanosRuleSenderIsFailingAlerts | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1173 | ThanosRuleHighRuleEvaluationFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1174 | ThanosNoRuleEvaluations | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1175 | ThanosRuleRuleEvaluationLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1176 | ThanosRuleGrpcErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1177 | ThanosRuleQueryHighDNSFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1178 | ThanosRuleAlertmanagerHighDNSFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1179 | ThanosRuleHighRuleEvaluationWarnings | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1180 | ThanosRuleNoEvaluationFor10Intervals | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1181 | ThanosRuleConfigReloadFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1182 | ThanosSidecarNoConnectionToStartedPrometheus | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1183 | ThanosSidecarBucketOperationsFailed | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1184 | ThanosStoreGrpcErrorRate | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1185 | ThanosStoreSeriesGateLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1186 | ThanosStoreBucketHighOperationFailures | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1187 | ThanosStoreObjstoreOperationLatencyHigh | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1191 | TraefikServiceDown | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1192 | TraefikHighHttp4xxErrorRateService | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1193 | TraefikHighHttp5xxErrorRateService | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1194 | TraefikCertificateExpiringImminently | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1195 | TraefikConfigReloadFailure | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1196 | TraefikCertificateExpiringSoon | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1206 | VllmRequestsPreempted | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1207 | VllmRequestsQueueing | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1208 | VllmRequestErrors | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1209 | VllmHighTimeToFirstToken | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1210 | VllmHighAbortRatio | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |
| 1215 | WindowsServerCpuUsage | Prometheus | goes quiet when its series disappears, and it references names that change under OTel: a copied rule would never fire. Add an absence or no-data check |

### Time window, schedule or suppression logic (0)

Business hours, mute timings and suppression rules live outside the query and are easy to drop. Each one encodes a decision that needs recording and rebuilding.

_None found._

### Non-default (magic) threshold (14)

Somebody chose this number for a reason, often after an incident. Ask the owner why, and write the reason down before it is reset to a default.

| # | Alert | Source | Detail |
|---|---|---|---|
| 57 | BlackboxProbeHttpFailure | Prometheus | threshold 199: ask the owner why 199, and record the reason |
| 342 | EtcdGrpcRequestsSlow | Prometheus | threshold 0.15: ask the owner why 0.15, and record the reason |
| 344 | EtcdHttpRequestsSlow | Prometheus | threshold 0.15: ask the owner why 0.15, and record the reason |
| 345 | EtcdMemberCommunicationSlow | Prometheus | threshold 0.15: ask the owner why 0.15, and record the reason |
| 468 | MimirRequestLatencyHigh | Prometheus | threshold 2.5: ask the owner why 2.5, and record the reason |
| 602 | HostRebooted | Prometheus | threshold 180: ask the owner why 180, and record the reason |
| 605 | IpmiSelAlmostFull | Prometheus | threshold 512: ask the owner why 512, and record the reason |
| 624 | IstioMixerPrometheusDispatchesLow | Prometheus | threshold 180: ask the owner why 180, and record the reason |
| 857 | NvidiaGpuFatalXidError | Prometheus | threshold 48: ask the owner why 48, and record the reason |
| 948 | PostgresqlTableNotAutoAnalyzed | Prometheus | threshold 24: ask the owner why 24, and record the reason |
| 994 | PrometheusTargetScrapingSlow | Prometheus | threshold 1.05: ask the owner why 1.05, and record the reason |
| 1138 | SystemdTimerMissedTrigger | Prometheus | threshold 24: ask the owner why 24, and record the reason |
| 1145 | ThanosCompactHasNotRun | Prometheus | threshold 24: ask the owner why 24, and record the reason |
| 1196 | TraefikCertificateExpiringSoon | Prometheus | threshold 14: ask the owner why 14, and record the reason |

### Duplicate or near-duplicate query (277)

Same or almost the same condition defined more than once. Migrate one and retire the rest, or merge them deliberately.

| # | Alert | Source | Detail |
|---|---|---|---|
| 53 | AzureApiReadRateLimitApproaching | Prometheus | group D1: near-duplicate of 'AzureApiWriteRateLimitApproaching' (Prometheus) |
| 54 | AzureApiWriteRateLimitApproaching | Prometheus | group D1: near-duplicate of 'AzureApiReadRateLimitApproaching' (Prometheus) |
| 62 | BlackboxSslCertificateWillExpireVerySoon | Prometheus | group D2: near-duplicate of 'BlackboxSslCertificateExpired' (Prometheus), 'BlackboxSslCertificateWillExpireSoon' (Prometheus) |
| 63 | BlackboxSslCertificateExpired | Prometheus | group D2: near-duplicate of 'BlackboxSslCertificateWillExpireVerySoon' (Prometheus), 'BlackboxSslCertificateWillExpireSoon' (Prometheus) |
| 65 | BlackboxSslCertificateWillExpireSoon | Prometheus | group D2: near-duplicate of 'BlackboxSslCertificateWillExpireVerySoon' (Prometheus), 'BlackboxSslCertificateExpired' (Prometheus) |
| 67 | CaddyHighHttp4xxErrorRateService | Prometheus | group D3: near-duplicate of 'CaddyHighHttp5xxErrorRateService' (Prometheus) |
| 68 | CaddyHighHttp5xxErrorRateService | Prometheus | group D3: near-duplicate of 'CaddyHighHttp4xxErrorRateService' (Prometheus) |
| 69 | CassandraHintsCount | Prometheus | group D4: near-duplicate of 'CassandraStorageExceptions(criteo)' (Prometheus), 'CassandraClientRequestUnavailableWrite(criteo)' (Prometheus), 'CassandraClientRequestUnavailableRead(criteo)' (Prometheus) |
| 71 | CassandraConnectionTimeoutsTotal(criteo) | Prometheus | group D5: near-duplicate of 'CassandraAuthenticationFailures' (Prometheus) |
| 72 | CassandraStorageExceptions(criteo) | Prometheus | group D4: near-duplicate of 'CassandraHintsCount' (Prometheus), 'CassandraClientRequestUnavailableWrite(criteo)' (Prometheus), 'CassandraClientRequestUnavailableRead(criteo)' (Prometheus) |
| 73 | CassandraTombstoneDump(criteo) | Prometheus | group D6: near-duplicate of 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 74 | CassandraClientRequestUnavailableWrite(criteo) | Prometheus | group D4: near-duplicate of 'CassandraHintsCount' (Prometheus), 'CassandraStorageExceptions(criteo)' (Prometheus), 'CassandraClientRequestUnavailableRead(criteo)' (Prometheus) |
| 75 | CassandraClientRequestUnavailableRead(criteo) | Prometheus | group D4: near-duplicate of 'CassandraHintsCount' (Prometheus), 'CassandraStorageExceptions(criteo)' (Prometheus), 'CassandraClientRequestUnavailableWrite(criteo)' (Prometheus) |
| 76 | CassandraClientRequestWriteFailure(criteo) | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 77 | CassandraClientRequestReadFailure(criteo) | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 78 | CassandraCompactionTaskPending | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 79 | CassandraViewwriteLatency | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 80 | CassandraCommitlogPendingTasks(criteo) | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 81 | CassandraCompactionExecutorBlockedTasks(criteo) | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 82 | CassandraFlushWriterBlockedTasks(criteo) | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 83 | CassandraRepairPendingTasks | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairBlockedTasks' (Prometheus) |
| 84 | CassandraRepairBlockedTasks | Prometheus | group D6: near-duplicate of 'CassandraTombstoneDump(criteo)' (Prometheus), 'CassandraClientRequestWriteFailure(criteo)' (Prometheus), 'CassandraClientRequestReadFailure(criteo)' (Prometheus), 'CassandraCompactionTaskPending' (Prometheus), 'CassandraViewwriteLatency' (Prometheus), 'CassandraCommitlogPendingTasks(criteo)' (Prometheus), 'CassandraCompactionExecutorBlockedTasks(criteo)' (Prometheus), 'CassandraFlushWriterBlockedTasks(criteo)' (Prometheus), 'CassandraRepairPendingTasks' (Prometheus) |
| 86 | CassandraAuthenticationFailures | Prometheus | group D5: near-duplicate of 'CassandraConnectionTimeoutsTotal(criteo)' (Prometheus) |
| 91 | CassandraClientRequestUnavailableWrite(instaclustr) | Prometheus | group D7: near-duplicate of 'CassandraClientRequestUnavailableRead(instaclustr)' (Prometheus) |
| 92 | CassandraClientRequestUnavailableRead(instaclustr) | Prometheus | group D7: near-duplicate of 'CassandraClientRequestUnavailableWrite(instaclustr)' (Prometheus) |
| 93 | CassandraClientRequestWriteFailure(instaclustr) | Prometheus | group D8: near-duplicate of 'CassandraClientRequestReadFailure(instaclustr)' (Prometheus) |
| 94 | CassandraClientRequestReadFailure(instaclustr) | Prometheus | group D8: near-duplicate of 'CassandraClientRequestWriteFailure(instaclustr)' (Prometheus) |
| 97 | CassandraCompactionExecutorBlockedTasks(instaclustr) | Prometheus | group D9: near-duplicate of 'CassandraFlushWriterBlockedTasks(instaclustr)' (Prometheus) |
| 98 | CassandraFlushWriterBlockedTasks(instaclustr) | Prometheus | group D9: near-duplicate of 'CassandraCompactionExecutorBlockedTasks(instaclustr)' (Prometheus) |
| 104 | CephMonitorLowSpace | Prometheus | group D10: near-duplicate of 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 105 | CephOsdNearFull | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 108 | CephMonitorClockSkew | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 109 | CephHealthError | Prometheus | group D11: near-duplicate of 'CephHealthWarning' (Prometheus) |
| 112 | CephOsdFull | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 113 | CephDaemonCrashDetected | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 115 | CephHealthWarning | Prometheus | group D11: near-duplicate of 'CephHealthError' (Prometheus) |
| 119 | CephPoolNearFull | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 120 | CephPoolBackfillFull | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 121 | CephPgNotScrubbed | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 122 | CephPgNotDeepScrubbed | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPoolFull' (Prometheus) |
| 124 | CephPoolFull | Prometheus | group D10: near-duplicate of 'CephMonitorLowSpace' (Prometheus), 'CephOsdNearFull' (Prometheus), 'CephMonitorClockSkew' (Prometheus), 'CephOsdFull' (Prometheus), 'CephDaemonCrashDetected' (Prometheus), 'CephPoolNearFull' (Prometheus), 'CephPoolBackfillFull' (Prometheus), 'CephPgNotScrubbed' (Prometheus), 'CephPgNotDeepScrubbed' (Prometheus) |
| 125 | Cert-managerAbsent | Prometheus | group D12: near-duplicate of 'NatsServerDown' (Prometheus), 'NvidiaDcgmExporterJobMissing' (Prometheus), 'PrometheusJobMissing' (Prometheus), 'PrometheusAlertmanagerJobMissing' (Prometheus) |
| 132 | CiliumAgentHighDeniedRate | Prometheus | group D13: near-duplicate of 'CiliumAgentConntrackTableFull' (Prometheus), 'CiliumAgentNatTableFull' (Prometheus), 'CiliumAgentHighDropRate' (Prometheus) |
| 133 | CiliumAgentConntrackTableFull | Prometheus | group D13: near-duplicate of 'CiliumAgentHighDeniedRate' (Prometheus), 'CiliumAgentNatTableFull' (Prometheus), 'CiliumAgentHighDropRate' (Prometheus) |
| 134 | CiliumAgentNatTableFull | Prometheus | group D13: near-duplicate of 'CiliumAgentHighDeniedRate' (Prometheus), 'CiliumAgentConntrackTableFull' (Prometheus), 'CiliumAgentHighDropRate' (Prometheus) |
| 147 | CiliumAgentHighDropRate | Prometheus | group D13: near-duplicate of 'CiliumAgentHighDeniedRate' (Prometheus), 'CiliumAgentConntrackTableFull' (Prometheus), 'CiliumAgentNatTableFull' (Prometheus) |
| 160 | ClickhouseNodeDown | Prometheus | group D14: near-duplicate of 'HadoopNameNodeDown' (Prometheus), 'HadoopResourceManagerDown' (Prometheus) |
| 165 | ClickhouseMemoryUsageCritical | Prometheus | group D15: near-duplicate of 'ClickhouseMemoryUsageWarning' (Prometheus) |
| 166 | ClickhouseMemoryUsageWarning | Prometheus | group D15: near-duplicate of 'ClickhouseMemoryUsageCritical' (Prometheus) |
| 167 | ClickhouseDiskSpaceCriticalOnDefault | Prometheus | group D16: near-duplicate of 'ClickhouseDiskSpaceLowOnDefault' (Prometheus) |
| 168 | ClickhouseDiskSpaceLowOnDefault | Prometheus | group D16: near-duplicate of 'ClickhouseDiskSpaceCriticalOnDefault' (Prometheus) |
| 184 | CloudflareHttp5xxErrorRate | Prometheus | group D17: near-duplicate of 'CloudflareHttp4xxErrorRate' (Prometheus) |
| 185 | CloudflareHttp4xxErrorRate | Prometheus | group D17: near-duplicate of 'CloudflareHttp5xxErrorRate' (Prometheus) |
| 209 | CorednsForwardPluginServfailRateCritical | Prometheus | group D18: near-duplicate of 'CorednsForwardPluginServfailRateHigh' (Prometheus) |
| 212 | CorednsServfailErrorRateCritical | Prometheus | group D19: near-duplicate of 'CorednsServfailErrorRateHigh' (Prometheus) |
| 215 | CorednsServfailErrorRateHigh | Prometheus | group D19: near-duplicate of 'CorednsServfailErrorRateCritical' (Prometheus) |
| 216 | CorednsForwardPluginServfailRateHigh | Prometheus | group D18: near-duplicate of 'CorednsForwardPluginServfailRateCritical' (Prometheus) |
| 219 | CortexAlertmanagerStateReplicationFailing | Prometheus | group D20: exact duplicate of 'MimirAlertmanagerReplicationFailing' (Prometheus) |
| 224 | CortexIngesterUnhealthy | Prometheus | group D21: near-duplicate of 'MimirIngesterUnhealthy' (Prometheus) |
| 227 | CortexKvStoreFailure | Prometheus | group D22: near-duplicate of 'MimirKvStoreFailure' (Prometheus) |
| 231 | CortexIngesterTsdbWalWritesFailing | Prometheus | group D23: exact duplicate of 'MimirIngesterTsdbWalWritesFailed' (Prometheus) |
| 232 | CortexIngesterTsdbHeadCompactionFailing | Prometheus | group D24: exact duplicate of 'MimirIngesterTsdbHeadCompactionFailed' (Prometheus) |
| 233 | CortexStore-gatewayBucketSyncFailure | Prometheus | group D25: exact duplicate of 'MimirStoreGatewayHasNotSyncedBucket' (Prometheus) |
| 234 | CortexCompactorHasNotRunCompaction | Prometheus | group D26: near-duplicate of 'MimirCompactorNotRunningCompaction' (Prometheus) |
| 235 | CortexAlertmanagerRingCheckFailing | Prometheus | group D27: exact duplicate of 'MimirAlertmanagerRingCheckFailing' (Prometheus) |
| 236 | CortexRulerTooManyFailedPushes | Prometheus | group D28: near-duplicate of 'MimirRulerTooManyFailedPushes' (Prometheus) |
| 237 | CortexAlertmanagerStatePersistFailing | Prometheus | group D29: exact duplicate of 'MimirAlertmanagerPersistStateFailing' (Prometheus) |
| 239 | CortexAlertmanagerConfigSyncFailing | Prometheus | group D30: exact duplicate of 'MimirAlertmanagerSyncConfigsFailing' (Prometheus) |
| 244 | CouchdbFileDescriptorsHigh | Prometheus | group D31: near-duplicate of 'JvmFileDescriptorsExhaustion' (Prometheus), 'PythonFileDescriptorsExhaustion' (Prometheus) |
| 255 | CouchdbReplicatorConnectionOwnerCrashing | Prometheus | group D32: near-duplicate of 'CouchdbReplicatorConnectionWorkerCrashing' (Prometheus) |
| 256 | CouchdbReplicatorConnectionWorkerCrashing | Prometheus | group D32: near-duplicate of 'CouchdbReplicatorConnectionOwnerCrashing' (Prometheus) |
| 257 | CouchdbRequestLatencyCritical | Prometheus | group D33: near-duplicate of 'CouchdbRequestLatencyHigh' (Prometheus) |
| 264 | CouchdbRequestLatencyHigh | Prometheus | group D33: near-duplicate of 'CouchdbRequestLatencyCritical' (Prometheus) |
| 278 | ContainerHighCpuUtilization | Prometheus | group D34: near-duplicate of 'ContainerLowCpuUtilization' (Prometheus) |
| 281 | ContainerLowCpuUtilization | Prometheus | group D34: near-duplicate of 'ContainerHighCpuUtilization' (Prometheus) |
| 282 | ContainerHighMemoryUsage | Prometheus | group D35: near-duplicate of 'ContainerLowMemoryUsage' (Prometheus) |
| 283 | ContainerLowMemoryUsage | Prometheus | group D35: near-duplicate of 'ContainerHighMemoryUsage' (Prometheus) |
| 289 | ElasticsearchClusterRed | Prometheus | group D36: near-duplicate of 'ElasticsearchClusterYellow' (Prometheus) |
| 293 | ElasticsearchHeapUsageTooHigh | Prometheus | group D37: near-duplicate of 'ElasticsearchHeapUsageWarning' (Prometheus) |
| 294 | ElasticsearchHeapUsageWarning | Prometheus | group D37: near-duplicate of 'ElasticsearchHeapUsageTooHigh' (Prometheus) |
| 295 | ElasticsearchDiskOutOfSpace | Prometheus | group D38: near-duplicate of 'ElasticsearchDiskSpaceLow' (Prometheus) |
| 296 | ElasticsearchDiskSpaceLow | Prometheus | group D38: near-duplicate of 'ElasticsearchDiskOutOfSpace' (Prometheus) |
| 298 | ElasticsearchClusterYellow | Prometheus | group D36: near-duplicate of 'ElasticsearchClusterRed' (Prometheus) |
| 299 | ElasticsearchRelocatingShardsTooLong | Prometheus | group D39: exact duplicate of 'ElasticsearchRelocatingShards' (Prometheus) |
| 300 | ElasticsearchInitializingShardsTooLong | Prometheus | group D40: exact duplicate of 'ElasticsearchInitializingShards' (Prometheus) |
| 309 | ElasticsearchRelocatingShards | Prometheus | group D39: exact duplicate of 'ElasticsearchRelocatingShardsTooLong' (Prometheus) |
| 310 | ElasticsearchInitializingShards | Prometheus | group D40: exact duplicate of 'ElasticsearchInitializingShardsTooLong' (Prometheus) |
| 315 | EnvoyHighDownstreamHttp5xxErrorRate | Prometheus | group D41: near-duplicate of 'EnvoyHighDownstreamHttp4xxErrorRate' (Prometheus) |
| 317 | EnvoyHighClusterUpstream5xxErrorRate | Prometheus | group D42: near-duplicate of 'EnvoyHighClusterUpstream4xxErrorRate' (Prometheus) |
| 320 | EnvoyHighDownstreamHttp4xxErrorRate | Prometheus | group D41: near-duplicate of 'EnvoyHighDownstreamHttp5xxErrorRate' (Prometheus) |
| 326 | EnvoyHighClusterUpstream4xxErrorRate | Prometheus | group D42: near-duplicate of 'EnvoyHighClusterUpstream5xxErrorRate' (Prometheus) |
| 328 | EnvoySslCertificateExpired | Prometheus | group D43: near-duplicate of 'EnvoySslCertificateExpiringSoon' (Prometheus) |
| 330 | EnvoySslCertificateExpiringSoon | Prometheus | group D43: near-duplicate of 'EnvoySslCertificateExpired' (Prometheus) |
| 333 | EtcdHighFsyncDurationsCritical | Prometheus | group D44: near-duplicate of 'EtcdHighFsyncDurations' (Prometheus) |
| 334 | EtcdHighFsyncDurations | Prometheus | group D44: near-duplicate of 'EtcdHighFsyncDurationsCritical' (Prometheus) |
| 338 | EtcdHighNumberOfFailedGrpcRequestsCritical | Prometheus | group D45: near-duplicate of 'EtcdHighNumberOfFailedGrpcRequestsWarning' (Prometheus) |
| 339 | EtcdHighNumberOfFailedHttpRequestsCritical | Prometheus | group D46: near-duplicate of 'EtcdHighNumberOfFailedHttpRequestsWarning' (Prometheus) |
| 341 | EtcdHighNumberOfFailedGrpcRequestsWarning | Prometheus | group D45: near-duplicate of 'EtcdHighNumberOfFailedGrpcRequestsCritical' (Prometheus) |
| 343 | EtcdHighNumberOfFailedHttpRequestsWarning | Prometheus | group D46: near-duplicate of 'EtcdHighNumberOfFailedHttpRequestsCritical' (Prometheus) |
| 355 | FluxKustomizationFailure | Prometheus | group D47: near-duplicate of 'FluxHelmreleaseFailure' (Prometheus) |
| 356 | FluxHelmreleaseFailure | Prometheus | group D47: near-duplicate of 'FluxKustomizationFailure' (Prometheus) |
| 357 | FluxSourceIssue | Prometheus | group D48: near-duplicate of 'FluxImageIssue' (Prometheus) |
| 358 | FluxImageIssue | Prometheus | group D48: near-duplicate of 'FluxSourceIssue' (Prometheus) |
| 360 | FreeswitchSessionsCritical | Prometheus | group D49: near-duplicate of 'FreeswitchSessionsWarning' (Prometheus) |
| 361 | FreeswitchSessionsWarning | Prometheus | group D49: near-duplicate of 'FreeswitchSessionsCritical' (Prometheus) |
| 410 | GrafanaAlloyOpentelemetryExporterFailingToSendData | Prometheus | group D50: near-duplicate of 'GrafanaAlloyOpentelemetryReceiverRefusingData' (Prometheus) |
| 411 | GrafanaAlloyOpentelemetryReceiverRefusingData | Prometheus | group D50: near-duplicate of 'GrafanaAlloyOpentelemetryExporterFailingToSendData' (Prometheus) |
| 416 | MimirCompactorNotRunningCompaction | Prometheus | group D26: near-duplicate of 'CortexCompactorHasNotRunCompaction' (Prometheus) |
| 419 | MimirIngesterReachingSeriesLimitCritical | Prometheus | group D51: near-duplicate of 'MimirIngesterReachingSeriesLimitWarning' (Prometheus) |
| 420 | MimirIngesterReachingTenantsLimitCritical | Prometheus | group D52: near-duplicate of 'MimirIngesterReachingTenantsLimitWarning' (Prometheus) |
| 422 | MimirIngesterReachingSeriesLimitWarning | Prometheus | group D51: near-duplicate of 'MimirIngesterReachingSeriesLimitCritical' (Prometheus) |
| 423 | MimirIngesterReachingTenantsLimitWarning | Prometheus | group D52: near-duplicate of 'MimirIngesterReachingTenantsLimitCritical' (Prometheus) |
| 427 | MimirIngesterUnhealthy | Prometheus | group D21: near-duplicate of 'CortexIngesterUnhealthy' (Prometheus) |
| 430 | MimirKvStoreFailure | Prometheus | group D22: near-duplicate of 'CortexKvStoreFailure' (Prometheus) |
| 432 | MimirIngesterTsdbHeadCompactionFailed | Prometheus | group D24: exact duplicate of 'CortexIngesterTsdbHeadCompactionFailing' (Prometheus) |
| 436 | MimirIngesterTsdbWalWritesFailed | Prometheus | group D23: exact duplicate of 'CortexIngesterTsdbWalWritesFailing' (Prometheus) |
| 437 | MimirStoreGatewayHasNotSyncedBucket | Prometheus | group D25: exact duplicate of 'CortexStore-gatewayBucketSyncFailure' (Prometheus) |
| 442 | MimirRulerTooManyFailedPushes | Prometheus | group D28: near-duplicate of 'CortexRulerTooManyFailedPushes' (Prometheus) |
| 445 | MimirAlertmanagerSyncConfigsFailing | Prometheus | group D30: exact duplicate of 'CortexAlertmanagerConfigSyncFailing' (Prometheus) |
| 446 | MimirAlertmanagerRingCheckFailing | Prometheus | group D27: exact duplicate of 'CortexAlertmanagerRingCheckFailing' (Prometheus) |
| 448 | MimirAlertmanagerReplicationFailing | Prometheus | group D20: exact duplicate of 'CortexAlertmanagerStateReplicationFailing' (Prometheus) |
| 449 | MimirAlertmanagerPersistStateFailing | Prometheus | group D29: exact duplicate of 'CortexAlertmanagerStatePersistFailing' (Prometheus) |
| 450 | MimirGoThreadsTooHighCritical | Prometheus | group D53: near-duplicate of 'MimirGoThreadsTooHighWarning' (Prometheus) |
| 453 | MimirCompactorNeverRunCompactionCritical | Prometheus | group D54: exact duplicate of 'MimirCompactorNeverRunCompactionWarning' (Prometheus) |
| 464 | MimirGossipMembersCountTooHigh | Prometheus | group D55: near-duplicate of 'MimirGossipMembersCountTooLow' (Prometheus) |
| 465 | MimirGossipMembersCountTooLow | Prometheus | group D55: near-duplicate of 'MimirGossipMembersCountTooHigh' (Prometheus) |
| 466 | MimirGoThreadsTooHighWarning | Prometheus | group D53: near-duplicate of 'MimirGoThreadsTooHighCritical' (Prometheus) |
| 467 | MimirCompactorNeverRunCompactionWarning | Prometheus | group D54: exact duplicate of 'MimirCompactorNeverRunCompactionCritical' (Prometheus) |
| 471 | TempoLiveStoreUnhealthy | Prometheus | group D56: near-duplicate of 'TempoMetricsGeneratorUnhealthy' (Prometheus), 'TempoDistributorUnhealthy' (Prometheus) |
| 472 | TempoMetricsGeneratorUnhealthy | Prometheus | group D56: near-duplicate of 'TempoLiveStoreUnhealthy' (Prometheus), 'TempoDistributorUnhealthy' (Prometheus) |
| 479 | TempoCompactionTooManyOutstandingBlocksCritical | Prometheus | group D57: near-duplicate of 'TempoCompactionTooManyOutstandingBlocksWarning' (Prometheus) |
| 485 | TempoLiveStorePartitionLagCritical | Prometheus | group D58: near-duplicate of 'TempoBlockBuilderPartitionLagCritical' (Prometheus), 'TempoMetricsGeneratorPartitionLagCritical' (Prometheus), 'TempoLiveStorePartitionLagWarning' (Prometheus) |
| 487 | TempoBlockBuilderPartitionLagCritical | Prometheus | group D58: near-duplicate of 'TempoLiveStorePartitionLagCritical' (Prometheus), 'TempoMetricsGeneratorPartitionLagCritical' (Prometheus), 'TempoLiveStorePartitionLagWarning' (Prometheus) |
| 489 | TempoMetricsGeneratorPartitionLagCritical | Prometheus | group D58: near-duplicate of 'TempoLiveStorePartitionLagCritical' (Prometheus), 'TempoBlockBuilderPartitionLagCritical' (Prometheus), 'TempoLiveStorePartitionLagWarning' (Prometheus) |
| 491 | TempoDistributorUnhealthy | Prometheus | group D56: near-duplicate of 'TempoLiveStoreUnhealthy' (Prometheus), 'TempoMetricsGeneratorUnhealthy' (Prometheus) |
| 492 | TempoCompactionTooManyOutstandingBlocksWarning | Prometheus | group D57: near-duplicate of 'TempoCompactionTooManyOutstandingBlocksCritical' (Prometheus) |
| 495 | TempoLiveStorePartitionLagWarning | Prometheus | group D58: near-duplicate of 'TempoLiveStorePartitionLagCritical' (Prometheus), 'TempoBlockBuilderPartitionLagCritical' (Prometheus), 'TempoMetricsGeneratorPartitionLagCritical' (Prometheus) |
| 499 | ProviderFailedBecauseNet_versionFailed | Prometheus | group D59: near-duplicate of 'ProviderFailedBecauseGetGenesisFailed' (Prometheus), 'ProviderFailedBecauseNet_versionTimeout' (Prometheus), 'ProviderFailedBecauseGetGenesisTimeout' (Prometheus) |
| 500 | ProviderFailedBecauseGetGenesisFailed | Prometheus | group D59: near-duplicate of 'ProviderFailedBecauseNet_versionFailed' (Prometheus), 'ProviderFailedBecauseNet_versionTimeout' (Prometheus), 'ProviderFailedBecauseGetGenesisTimeout' (Prometheus) |
| 501 | ProviderFailedBecauseNet_versionTimeout | Prometheus | group D59: near-duplicate of 'ProviderFailedBecauseNet_versionFailed' (Prometheus), 'ProviderFailedBecauseGetGenesisFailed' (Prometheus), 'ProviderFailedBecauseGetGenesisTimeout' (Prometheus) |
| 502 | ProviderFailedBecauseGetGenesisTimeout | Prometheus | group D59: near-duplicate of 'ProviderFailedBecauseNet_versionFailed' (Prometheus), 'ProviderFailedBecauseGetGenesisFailed' (Prometheus), 'ProviderFailedBecauseNet_versionTimeout' (Prometheus) |
| 503 | StoreConnectionVerySlow | Prometheus | group D60: near-duplicate of 'StoreConnectionSlow' (Prometheus) |
| 505 | StoreConnectionSlow | Prometheus | group D60: near-duplicate of 'StoreConnectionVerySlow' (Prometheus) |
| 507 | HadoopNameNodeDown | Prometheus | group D14: near-duplicate of 'ClickhouseNodeDown' (Prometheus), 'HadoopResourceManagerDown' (Prometheus) |
| 508 | HadoopResourceManagerDown | Prometheus | group D14: near-duplicate of 'ClickhouseNodeDown' (Prometheus), 'HadoopNameNodeDown' (Prometheus) |
| 526 | HaproxyHighHttp4xxErrorRateBackend | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp5xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer' (Prometheus), 'HaproxyHighHttp4xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer(v1)' (Prometheus) |
| 527 | HaproxyHighHttp5xxErrorRateBackend | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp4xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer' (Prometheus), 'HaproxyHighHttp4xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer(v1)' (Prometheus) |
| 528 | HaproxyHighHttp4xxErrorRateServer | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp4xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer' (Prometheus), 'HaproxyHighHttp4xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer(v1)' (Prometheus) |
| 529 | HaproxyHighHttp5xxErrorRateServer | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp4xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer' (Prometheus), 'HaproxyHighHttp4xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer(v1)' (Prometheus) |
| 530 | HaproxyServerResponseErrors | Prometheus | group D62: near-duplicate of 'HaproxyServerResponseErrors(v1)' (Prometheus) |
| 532 | HaproxyServerConnectionErrors | Prometheus | group D63: near-duplicate of 'HaproxyServerConnectionErrors(v1)' (Prometheus) |
| 535 | HaproxyRetryHigh | Prometheus | group D64: near-duplicate of 'HaproxyRetryHigh(v1)' (Prometheus) |
| 536 | HaproxyServerHealthcheckFailure | Prometheus | group D65: exact duplicate of 'HaproxyServerHealthcheckFailure(v1)' (Prometheus) |
| 543 | HaproxyHighHttp4xxErrorRateBackend(v1) | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp4xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer(v1)' (Prometheus) |
| 544 | HaproxyHighHttp5xxErrorRateBackend(v1) | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp4xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer' (Prometheus), 'HaproxyHighHttp4xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer(v1)' (Prometheus) |
| 545 | HaproxyHighHttp4xxErrorRateServer(v1) | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp4xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer' (Prometheus), 'HaproxyHighHttp4xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer(v1)' (Prometheus) |
| 546 | HaproxyHighHttp5xxErrorRateServer(v1) | Prometheus | group D61: near-duplicate of 'HaproxyHighHttp4xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer' (Prometheus), 'HaproxyHighHttp5xxErrorRateServer' (Prometheus), 'HaproxyHighHttp4xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp5xxErrorRateBackend(v1)' (Prometheus), 'HaproxyHighHttp4xxErrorRateServer(v1)' (Prometheus) |
| 547 | HaproxyServerResponseErrors(v1) | Prometheus | group D62: near-duplicate of 'HaproxyServerResponseErrors' (Prometheus) |
| 549 | HaproxyServerConnectionErrors(v1) | Prometheus | group D63: near-duplicate of 'HaproxyServerConnectionErrors' (Prometheus) |
| 552 | HaproxyRetryHigh(v1) | Prometheus | group D64: near-duplicate of 'HaproxyRetryHigh' (Prometheus) |
| 553 | HaproxyServerHealthcheckFailure(v1) | Prometheus | group D65: exact duplicate of 'HaproxyServerHealthcheckFailure' (Prometheus) |
| 579 | HostFileDescriptorsLimitCritical | Prometheus | group D66: near-duplicate of 'HostFileDescriptorsLimitWarning' (Prometheus) |
| 581 | HostFileDescriptorsLimitWarning | Prometheus | group D66: near-duplicate of 'HostFileDescriptorsLimitCritical' (Prometheus) |
| 606 | IpmiTemperatureSensorCritical | Prometheus | group D67: near-duplicate of 'IpmiTemperatureSensorWarning' (Prometheus) |
| 607 | IpmiFanSpeedSensorCritical | Prometheus | group D68: near-duplicate of 'IpmiFanSpeedSensorWarning' (Prometheus) |
| 609 | IpmiVoltageSensorCritical | Prometheus | group D69: near-duplicate of 'IpmiVoltageSensorWarning' (Prometheus) |
| 610 | IpmiCurrentSensorCritical | Prometheus | group D70: near-duplicate of 'IpmiCurrentSensorWarning' (Prometheus) |
| 611 | IpmiPowerSensorCritical | Prometheus | group D71: near-duplicate of 'IpmiPowerSensorWarning' (Prometheus) |
| 615 | IpmiTemperatureSensorWarning | Prometheus | group D67: near-duplicate of 'IpmiTemperatureSensorCritical' (Prometheus) |
| 616 | IpmiFanSpeedSensorWarning | Prometheus | group D68: near-duplicate of 'IpmiFanSpeedSensorCritical' (Prometheus) |
| 617 | IpmiVoltageSensorWarning | Prometheus | group D69: near-duplicate of 'IpmiVoltageSensorCritical' (Prometheus) |
| 618 | IpmiCurrentSensorWarning | Prometheus | group D70: near-duplicate of 'IpmiCurrentSensorCritical' (Prometheus) |
| 619 | IpmiPowerSensorWarning | Prometheus | group D71: near-duplicate of 'IpmiPowerSensorCritical' (Prometheus) |
| 625 | IstioHighTotalRequestRate | Prometheus | group D72: near-duplicate of 'IstioLowTotalRequestRate' (Prometheus) |
| 626 | IstioLowTotalRequestRate | Prometheus | group D72: near-duplicate of 'IstioHighTotalRequestRate' (Prometheus) |
| 627 | IstioHigh4xxErrorRate | Prometheus | group D73: near-duplicate of 'IstioHigh5xxErrorRate' (Prometheus) |
| 628 | IstioHigh5xxErrorRate | Prometheus | group D73: near-duplicate of 'IstioHigh4xxErrorRate' (Prometheus) |
| 648 | JaegerQueryServiceHighErrorRate | Prometheus | group D74: near-duplicate of 'JaegerServiceDiscoveryErrors' (Prometheus) |
| 649 | JaegerQueryServiceSlowResponses | Prometheus | group D75: near-duplicate of 'JaegerSlowSingleTraceRetrieval' (Prometheus) |
| 650 | JaegerSlowSingleTraceRetrieval | Prometheus | group D75: near-duplicate of 'JaegerQueryServiceSlowResponses' (Prometheus) |
| 651 | JaegerServiceDiscoveryErrors | Prometheus | group D74: near-duplicate of 'JaegerQueryServiceHighErrorRate' (Prometheus) |
| 661 | JuniperCriticalBandwidthUsage1gib | Prometheus | group D76: near-duplicate of 'JuniperWarningBandwidthUsage1gib' (Prometheus) |
| 662 | JuniperWarningBandwidthUsage1gib | Prometheus | group D76: near-duplicate of 'JuniperCriticalBandwidthUsage1gib' (Prometheus) |
| 667 | JvmFileDescriptorsExhaustion | Prometheus | group D31: exact duplicate of 'PythonFileDescriptorsExhaustion' (Prometheus); near-duplicate of 'CouchdbFileDescriptorsHigh' (Prometheus) |
| 701 | KubernetesNodeMemoryPressure | Prometheus | group D77: near-duplicate of 'KubernetesNodeDiskPressure' (Prometheus), 'KubernetesNodeNetworkUnavailable' (Prometheus), 'KubernetesNodeNotReady' (Prometheus) |
| 702 | KubernetesNodeDiskPressure | Prometheus | group D77: near-duplicate of 'KubernetesNodeMemoryPressure' (Prometheus), 'KubernetesNodeNetworkUnavailable' (Prometheus), 'KubernetesNodeNotReady' (Prometheus) |
| 706 | KubernetesNodeNetworkUnavailable | Prometheus | group D77: near-duplicate of 'KubernetesNodeMemoryPressure' (Prometheus), 'KubernetesNodeDiskPressure' (Prometheus), 'KubernetesNodeNotReady' (Prometheus) |
| 707 | KubernetesNodeNotReady | Prometheus | group D77: near-duplicate of 'KubernetesNodeMemoryPressure' (Prometheus), 'KubernetesNodeDiskPressure' (Prometheus), 'KubernetesNodeNetworkUnavailable' (Prometheus) |
| 742 | KubernetesClientCertificateExpiresSoon | Prometheus | group D78: near-duplicate of 'KubernetesClientCertificateExpiresNextWeek' (Prometheus) |
| 743 | KubernetesClientCertificateExpiresNextWeek | Prometheus | group D78: near-duplicate of 'KubernetesClientCertificateExpiresSoon' (Prometheus) |
| 758 | LokiProcessTooManyRestarts | Prometheus | group D79: near-duplicate of 'PrometheusTooManyRestarts' (Prometheus) |
| 760 | LonghornVolumeFaulted | Prometheus | group D80: near-duplicate of 'LonghornVolumeDegraded' (Prometheus) |
| 763 | LonghornVolumeDegraded | Prometheus | group D80: near-duplicate of 'LonghornVolumeFaulted' (Prometheus) |
| 773 | MemcachedConnectionLimitApproaching(>95%) | Prometheus | group D81: near-duplicate of 'MemcachedConnectionLimitApproaching(>80%)' (Prometheus) |
| 774 | MemcachedConnectionLimitApproaching(>80%) | Prometheus | group D81: near-duplicate of 'MemcachedConnectionLimitApproaching(>95%)' (Prometheus) |
| 785 | MongodbReplicationStatus8 | Prometheus | group D82: near-duplicate of 'MongodbReplicationStatus3' (Prometheus), 'MongodbReplicationStatus6' (Prometheus), 'MongodbReplicationStatus9' (Prometheus), 'MongodbReplicationStatus10' (Prometheus) |
| 788 | MongodbReplicationStatus3 | Prometheus | group D82: near-duplicate of 'MongodbReplicationStatus8' (Prometheus), 'MongodbReplicationStatus6' (Prometheus), 'MongodbReplicationStatus9' (Prometheus), 'MongodbReplicationStatus10' (Prometheus) |
| 789 | MongodbReplicationStatus6 | Prometheus | group D82: near-duplicate of 'MongodbReplicationStatus8' (Prometheus), 'MongodbReplicationStatus3' (Prometheus), 'MongodbReplicationStatus9' (Prometheus), 'MongodbReplicationStatus10' (Prometheus) |
| 790 | MongodbReplicationStatus9 | Prometheus | group D82: near-duplicate of 'MongodbReplicationStatus8' (Prometheus), 'MongodbReplicationStatus3' (Prometheus), 'MongodbReplicationStatus6' (Prometheus), 'MongodbReplicationStatus10' (Prometheus) |
| 791 | MongodbReplicationStatus10 | Prometheus | group D82: near-duplicate of 'MongodbReplicationStatus8' (Prometheus), 'MongodbReplicationStatus3' (Prometheus), 'MongodbReplicationStatus6' (Prometheus), 'MongodbReplicationStatus9' (Prometheus) |
| 803 | MongodbWiredtigerReadTicketsExhausted | Prometheus | group D83: near-duplicate of 'MongodbWiredtigerWriteTicketsExhausted' (Prometheus) |
| 804 | MongodbWiredtigerWriteTicketsExhausted | Prometheus | group D83: near-duplicate of 'MongodbWiredtigerReadTicketsExhausted' (Prometheus) |
| 825 | NatsServerDown | Prometheus | group D12: near-duplicate of 'Cert-managerAbsent' (Prometheus), 'NvidiaDcgmExporterJobMissing' (Prometheus), 'PrometheusJobMissing' (Prometheus), 'PrometheusAlertmanagerJobMissing' (Prometheus) |
| 838 | NetdataHighCpuUsage | Prometheus | group D84: near-duplicate of 'NetdataCpuStealNoisyNeighbor' (Prometheus) |
| 839 | NetdataCpuStealNoisyNeighbor | Prometheus | group D84: near-duplicate of 'NetdataHighCpuUsage' (Prometheus) |
| 847 | NginxHighHttp4xxErrorRate | Prometheus | group D85: near-duplicate of 'NginxHighHttp5xxErrorRate' (Prometheus) |
| 848 | NginxHighHttp5xxErrorRate | Prometheus | group D85: near-duplicate of 'NginxHighHttp4xxErrorRate' (Prometheus) |
| 855 | NvidiaDcgmExporterJobMissing | Prometheus | group D12: near-duplicate of 'Cert-managerAbsent' (Prometheus), 'NatsServerDown' (Prometheus), 'PrometheusJobMissing' (Prometheus), 'PrometheusAlertmanagerJobMissing' (Prometheus) |
| 871 | OpensearchDiskHighWatermarkReached | Prometheus | group D86: near-duplicate of 'OpensearchDiskLowWatermarkReached' (Prometheus) |
| 872 | OpensearchDiskLowWatermarkReached | Prometheus | group D86: near-duplicate of 'OpensearchDiskHighWatermarkReached' (Prometheus) |
| 873 | OpensearchIsRed | Prometheus | group D87: near-duplicate of 'OpensearchIsYellow' (Prometheus) |
| 874 | OpensearchIsYellow | Prometheus | group D87: near-duplicate of 'OpensearchIsRed' (Prometheus) |
| 880 | OpenstackExporterDown | Prometheus | group D88: near-duplicate of 'OpentelemetryCollectorDown' (Prometheus), 'SnmpTargetDown' (Prometheus) |
| 900 | OpentelemetryCollectorDown | Prometheus | group D88: near-duplicate of 'OpenstackExporterDown' (Prometheus), 'SnmpTargetDown' (Prometheus) |
| 916 | OracleDbTablespaceFull(>95%) | Prometheus | group D89: near-duplicate of 'OracleDbTablespaceReachingCapacity(>85%)' (Prometheus) |
| 917 | OracleDbTablespaceReachingCapacity(>85%) | Prometheus | group D89: near-duplicate of 'OracleDbTablespaceFull(>95%)' (Prometheus) |
| 918 | OracleDbSessionsReachingLimit(>85%) | Prometheus | group D90: near-duplicate of 'OracleDbProcessesReachingLimit(>85%)' (Prometheus) |
| 919 | OracleDbProcessesReachingLimit(>85%) | Prometheus | group D90: near-duplicate of 'OracleDbSessionsReachingLimit(>85%)' (Prometheus) |
| 925 | PgbouncerServerConnectionSaturationCritical | Prometheus | group D91: near-duplicate of 'PgbouncerServerConnectionSaturationWarning' (Prometheus) |
| 928 | PgbouncerServerConnectionSaturationWarning | Prometheus | group D91: near-duplicate of 'PgbouncerServerConnectionSaturationCritical' (Prometheus) |
| 961 | ProcessExporterHighMemoryUsage | Prometheus | group D92: near-duplicate of 'ProcessExporterHighSwapUsage' (Prometheus) |
| 963 | ProcessExporterFileDescriptorsExhausted | Prometheus | group D93: near-duplicate of 'ProcessExporterHighFileDescriptorUsage' (Prometheus) |
| 964 | ProcessExporterHighFileDescriptorUsage | Prometheus | group D93: near-duplicate of 'ProcessExporterFileDescriptorsExhausted' (Prometheus) |
| 965 | ProcessExporterHighSwapUsage | Prometheus | group D92: near-duplicate of 'ProcessExporterHighMemoryUsage' (Prometheus) |
| 973 | PrometheusJobMissing | Prometheus | group D12: near-duplicate of 'Cert-managerAbsent' (Prometheus), 'NatsServerDown' (Prometheus), 'NvidiaDcgmExporterJobMissing' (Prometheus), 'PrometheusAlertmanagerJobMissing' (Prometheus) |
| 974 | PrometheusAlertmanagerJobMissing | Prometheus | group D12: near-duplicate of 'Cert-managerAbsent' (Prometheus), 'NatsServerDown' (Prometheus), 'NvidiaDcgmExporterJobMissing' (Prometheus), 'PrometheusJobMissing' (Prometheus) |
| 991 | PrometheusTooManyRestarts | Prometheus | group D79: near-duplicate of 'LokiProcessTooManyRestarts' (Prometheus) |
| 1008 | PveNodeDown | Prometheus | group D94: near-duplicate of 'PveVm/ctDown' (Prometheus) |
| 1010 | PveVm/ctDown | Prometheus | group D94: near-duplicate of 'PveNodeDown' (Prometheus) |
| 1013 | PveStorageAlmostFull | Prometheus | group D95: near-duplicate of 'PveStorageFillingUp' (Prometheus) |
| 1014 | PveStorageFillingUp | Prometheus | group D95: near-duplicate of 'PveStorageAlmostFull' (Prometheus) |
| 1018 | PulsarSubscriptionVeryHighNumberOfBacklogEntries | Prometheus | group D96: near-duplicate of 'PulsarSubscriptionHighNumberOfBacklogEntries' (Prometheus) |
| 1019 | PulsarTopicVeryLargeBacklogStorageSize | Prometheus | group D97: near-duplicate of 'PulsarTopicLargeBacklogStorageSize' (Prometheus) |
| 1024 | PulsarSubscriptionHighNumberOfBacklogEntries | Prometheus | group D96: near-duplicate of 'PulsarSubscriptionVeryHighNumberOfBacklogEntries' (Prometheus) |
| 1025 | PulsarTopicLargeBacklogStorageSize | Prometheus | group D97: near-duplicate of 'PulsarTopicVeryLargeBacklogStorageSize' (Prometheus) |
| 1030 | PythonFileDescriptorsExhaustion | Prometheus | group D31: exact duplicate of 'JvmFileDescriptorsExhaustion' (Prometheus); near-duplicate of 'CouchdbFileDescriptorsHigh' (Prometheus) |
| 1036 | RabbitmqInstanceTooManyConnections | Prometheus | group D98: exact duplicate of 'RabbitmqTooManyConnections' (Prometheus) |
| 1037 | RabbitmqNoConsumer | Prometheus | group D99: near-duplicate of 'RabbitmqNoQueueConsumer' (Prometheus) |
| 1049 | RabbitmqTooManyConnections | Prometheus | group D98: exact duplicate of 'RabbitmqInstanceTooManyConnections' (Prometheus) |
| 1055 | RabbitmqNoQueueConsumer | Prometheus | group D99: near-duplicate of 'RabbitmqNoConsumer' (Prometheus) |
| 1079 | SmartDeviceTemperatureCritical | Prometheus | group D100: near-duplicate of 'SmartDeviceTemperatureOverTripValue' (Prometheus), 'SmartDeviceTemperatureWarning' (Prometheus), 'SmartDeviceTemperatureNearingTripValue' (Prometheus) |
| 1080 | SmartDeviceTemperatureOverTripValue | Prometheus | group D100: near-duplicate of 'SmartDeviceTemperatureCritical' (Prometheus), 'SmartDeviceTemperatureWarning' (Prometheus), 'SmartDeviceTemperatureNearingTripValue' (Prometheus) |
| 1081 | SmartDeviceTemperatureWarning | Prometheus | group D100: near-duplicate of 'SmartDeviceTemperatureCritical' (Prometheus), 'SmartDeviceTemperatureOverTripValue' (Prometheus), 'SmartDeviceTemperatureNearingTripValue' (Prometheus) |
| 1082 | SmartDeviceTemperatureNearingTripValue | Prometheus | group D100: near-duplicate of 'SmartDeviceTemperatureCritical' (Prometheus), 'SmartDeviceTemperatureOverTripValue' (Prometheus), 'SmartDeviceTemperatureWarning' (Prometheus) |
| 1095 | SnmpTargetDown | Prometheus | group D88: near-duplicate of 'OpenstackExporterDown' (Prometheus), 'OpentelemetryCollectorDown' (Prometheus) |
| 1104 | SolrDiskSpaceVeryLow | Prometheus | group D101: near-duplicate of 'SolrDiskSpaceLow' (Prometheus) |
| 1105 | SolrDiskSpaceLow | Prometheus | group D101: near-duplicate of 'SolrDiskSpaceVeryLow' (Prometheus) |
| 1107 | SolrReplicationErrors | Prometheus | group D102: near-duplicate of 'SolrQueryErrors' (Prometheus) |
| 1111 | SolrQueryErrors | Prometheus | group D102: near-duplicate of 'SolrReplicationErrors' (Prometheus) |
| 1129 | SslCertificateRevoked | Prometheus | group D103: near-duplicate of 'SslCertificateOcspStatusUnknown' (Prometheus) |
| 1130 | SslCertificateOcspStatusUnknown | Prometheus | group D103: near-duplicate of 'SslCertificateRevoked' (Prometheus) |
| 1144 | ThanosCompactBucketHighOperationFailures | Prometheus | group D104: near-duplicate of 'ThanosStoreBucketHighOperationFailures' (Prometheus) |
| 1146 | ThanosCompactIsDown | Prometheus | group D105: near-duplicate of 'ThanosQueryIsDown' (Prometheus), 'ThanosReceiveIsDown' (Prometheus), 'ThanosRuleIsDown' (Prometheus), 'ThanosSidecarIsDown' (Prometheus), 'ThanosStoreIsDown' (Prometheus), 'ThanosBucketReplicateIsDown' (Prometheus) |
| 1147 | ThanosQueryIsDown | Prometheus | group D105: near-duplicate of 'ThanosCompactIsDown' (Prometheus), 'ThanosReceiveIsDown' (Prometheus), 'ThanosRuleIsDown' (Prometheus), 'ThanosSidecarIsDown' (Prometheus), 'ThanosStoreIsDown' (Prometheus), 'ThanosBucketReplicateIsDown' (Prometheus) |
| 1148 | ThanosReceiveIsDown | Prometheus | group D105: near-duplicate of 'ThanosCompactIsDown' (Prometheus), 'ThanosQueryIsDown' (Prometheus), 'ThanosRuleIsDown' (Prometheus), 'ThanosSidecarIsDown' (Prometheus), 'ThanosStoreIsDown' (Prometheus), 'ThanosBucketReplicateIsDown' (Prometheus) |
| 1149 | ThanosRuleIsDown | Prometheus | group D105: near-duplicate of 'ThanosCompactIsDown' (Prometheus), 'ThanosQueryIsDown' (Prometheus), 'ThanosReceiveIsDown' (Prometheus), 'ThanosSidecarIsDown' (Prometheus), 'ThanosStoreIsDown' (Prometheus), 'ThanosBucketReplicateIsDown' (Prometheus) |
| 1150 | ThanosSidecarIsDown | Prometheus | group D105: near-duplicate of 'ThanosCompactIsDown' (Prometheus), 'ThanosQueryIsDown' (Prometheus), 'ThanosReceiveIsDown' (Prometheus), 'ThanosRuleIsDown' (Prometheus), 'ThanosStoreIsDown' (Prometheus), 'ThanosBucketReplicateIsDown' (Prometheus) |
| 1151 | ThanosStoreIsDown | Prometheus | group D105: near-duplicate of 'ThanosCompactIsDown' (Prometheus), 'ThanosQueryIsDown' (Prometheus), 'ThanosReceiveIsDown' (Prometheus), 'ThanosRuleIsDown' (Prometheus), 'ThanosSidecarIsDown' (Prometheus), 'ThanosBucketReplicateIsDown' (Prometheus) |
| 1152 | ThanosBucketReplicateIsDown | Prometheus | group D105: near-duplicate of 'ThanosCompactIsDown' (Prometheus), 'ThanosQueryIsDown' (Prometheus), 'ThanosReceiveIsDown' (Prometheus), 'ThanosRuleIsDown' (Prometheus), 'ThanosSidecarIsDown' (Prometheus), 'ThanosStoreIsDown' (Prometheus) |
| 1153 | ThanosQueryHttpRequestQueryErrorRateHigh | Prometheus | group D106: near-duplicate of 'ThanosQueryHttpRequestQueryRangeErrorRateHigh' (Prometheus), 'ThanosReceiveHttpRequestErrorRateHigh' (Prometheus) |
| 1154 | ThanosQueryHttpRequestQueryRangeErrorRateHigh | Prometheus | group D106: near-duplicate of 'ThanosQueryHttpRequestQueryErrorRateHigh' (Prometheus), 'ThanosReceiveHttpRequestErrorRateHigh' (Prometheus) |
| 1155 | ThanosQueryInstantLatencyHigh | Prometheus | group D107: near-duplicate of 'ThanosQueryRangeLatencyHigh' (Prometheus), 'ThanosReceiveHttpRequestLatencyHigh' (Prometheus) |
| 1156 | ThanosQueryRangeLatencyHigh | Prometheus | group D107: near-duplicate of 'ThanosQueryInstantLatencyHigh' (Prometheus), 'ThanosReceiveHttpRequestLatencyHigh' (Prometheus) |
| 1157 | ThanosQueryGrpcServerErrorRate | Prometheus | group D108: near-duplicate of 'ThanosRuleGrpcErrorRate' (Prometheus), 'ThanosStoreGrpcErrorRate' (Prometheus) |
| 1162 | ThanosReceiveHttpRequestErrorRateHigh | Prometheus | group D106: near-duplicate of 'ThanosQueryHttpRequestQueryErrorRateHigh' (Prometheus), 'ThanosQueryHttpRequestQueryRangeErrorRateHigh' (Prometheus) |
| 1163 | ThanosReceiveHttpRequestLatencyHigh | Prometheus | group D107: near-duplicate of 'ThanosQueryInstantLatencyHigh' (Prometheus), 'ThanosQueryRangeLatencyHigh' (Prometheus) |
| 1176 | ThanosRuleGrpcErrorRate | Prometheus | group D108: near-duplicate of 'ThanosQueryGrpcServerErrorRate' (Prometheus), 'ThanosStoreGrpcErrorRate' (Prometheus) |
| 1184 | ThanosStoreGrpcErrorRate | Prometheus | group D108: near-duplicate of 'ThanosQueryGrpcServerErrorRate' (Prometheus), 'ThanosRuleGrpcErrorRate' (Prometheus) |
| 1186 | ThanosStoreBucketHighOperationFailures | Prometheus | group D104: near-duplicate of 'ThanosCompactBucketHighOperationFailures' (Prometheus) |
| 1189 | TraefikHighHttp4xxErrorRateBackend | Prometheus | group D109: near-duplicate of 'TraefikHighHttp5xxErrorRateBackend' (Prometheus) |
| 1190 | TraefikHighHttp5xxErrorRateBackend | Prometheus | group D109: near-duplicate of 'TraefikHighHttp4xxErrorRateBackend' (Prometheus) |
| 1192 | TraefikHighHttp4xxErrorRateService | Prometheus | group D110: near-duplicate of 'TraefikHighHttp5xxErrorRateService' (Prometheus) |
| 1193 | TraefikHighHttp5xxErrorRateService | Prometheus | group D110: near-duplicate of 'TraefikHighHttp4xxErrorRateService' (Prometheus) |
| 1194 | TraefikCertificateExpiringImminently | Prometheus | group D111: near-duplicate of 'TraefikCertificateExpiringSoon' (Prometheus) |
| 1196 | TraefikCertificateExpiringSoon | Prometheus | group D111: near-duplicate of 'TraefikCertificateExpiringImminently' (Prometheus) |
| 1208 | VllmRequestErrors | Prometheus | group D112: near-duplicate of 'VllmHighAbortRatio' (Prometheus) |
| 1210 | VllmHighAbortRatio | Prometheus | group D112: near-duplicate of 'VllmRequestErrors' (Prometheus) |

### Very old or never modified (0)

Untouched for years. It may still be right, or it may watch something that no longer exists. Ask.

_None found._

### Disabled, paused or muted (0)

Not active today. Migrating it adds noise; dropping it is usually right, but confirm first.

_None found._

## Duplicate groups

| Group | Kind | Alerts |
|---|---|---|
| D1 | near | AzureApiReadRateLimitApproaching (Prometheus); AzureApiWriteRateLimitApproaching (Prometheus) |
| D2 | near | BlackboxSslCertificateWillExpireVerySoon (Prometheus); BlackboxSslCertificateExpired (Prometheus); BlackboxSslCertificateWillExpireSoon (Prometheus) |
| D3 | near | CaddyHighHttp4xxErrorRateService (Prometheus); CaddyHighHttp5xxErrorRateService (Prometheus) |
| D4 | near | CassandraHintsCount (Prometheus); CassandraStorageExceptions(criteo) (Prometheus); CassandraClientRequestUnavailableWrite(criteo) (Prometheus); CassandraClientRequestUnavailableRead(criteo) (Prometheus) |
| D5 | near | CassandraConnectionTimeoutsTotal(criteo) (Prometheus); CassandraAuthenticationFailures (Prometheus) |
| D6 | near | CassandraTombstoneDump(criteo) (Prometheus); CassandraClientRequestWriteFailure(criteo) (Prometheus); CassandraClientRequestReadFailure(criteo) (Prometheus); CassandraCompactionTaskPending (Prometheus); CassandraViewwriteLatency (Prometheus); CassandraCommitlogPendingTasks(criteo) (Prometheus); CassandraCompactionExecutorBlockedTasks(criteo) (Prometheus); CassandraFlushWriterBlockedTasks(criteo) (Prometheus); CassandraRepairPendingTasks (Prometheus); CassandraRepairBlockedTasks (Prometheus) |
| D7 | near | CassandraClientRequestUnavailableWrite(instaclustr) (Prometheus); CassandraClientRequestUnavailableRead(instaclustr) (Prometheus) |
| D8 | near | CassandraClientRequestWriteFailure(instaclustr) (Prometheus); CassandraClientRequestReadFailure(instaclustr) (Prometheus) |
| D9 | near | CassandraCompactionExecutorBlockedTasks(instaclustr) (Prometheus); CassandraFlushWriterBlockedTasks(instaclustr) (Prometheus) |
| D10 | near | CephMonitorLowSpace (Prometheus); CephOsdNearFull (Prometheus); CephMonitorClockSkew (Prometheus); CephOsdFull (Prometheus); CephDaemonCrashDetected (Prometheus); CephPoolNearFull (Prometheus); CephPoolBackfillFull (Prometheus); CephPgNotScrubbed (Prometheus); CephPgNotDeepScrubbed (Prometheus); CephPoolFull (Prometheus) |
| D11 | near | CephHealthError (Prometheus); CephHealthWarning (Prometheus) |
| D12 | near | Cert-managerAbsent (Prometheus); NatsServerDown (Prometheus); NvidiaDcgmExporterJobMissing (Prometheus); PrometheusJobMissing (Prometheus); PrometheusAlertmanagerJobMissing (Prometheus) |
| D13 | near | CiliumAgentHighDeniedRate (Prometheus); CiliumAgentConntrackTableFull (Prometheus); CiliumAgentNatTableFull (Prometheus); CiliumAgentHighDropRate (Prometheus) |
| D14 | near | ClickhouseNodeDown (Prometheus); HadoopNameNodeDown (Prometheus); HadoopResourceManagerDown (Prometheus) |
| D15 | near | ClickhouseMemoryUsageCritical (Prometheus); ClickhouseMemoryUsageWarning (Prometheus) |
| D16 | near | ClickhouseDiskSpaceCriticalOnDefault (Prometheus); ClickhouseDiskSpaceLowOnDefault (Prometheus) |
| D17 | near | CloudflareHttp5xxErrorRate (Prometheus); CloudflareHttp4xxErrorRate (Prometheus) |
| D18 | near | CorednsForwardPluginServfailRateCritical (Prometheus); CorednsForwardPluginServfailRateHigh (Prometheus) |
| D19 | near | CorednsServfailErrorRateCritical (Prometheus); CorednsServfailErrorRateHigh (Prometheus) |
| D20 | exact | CortexAlertmanagerStateReplicationFailing (Prometheus); MimirAlertmanagerReplicationFailing (Prometheus) |
| D21 | near | CortexIngesterUnhealthy (Prometheus); MimirIngesterUnhealthy (Prometheus) |
| D22 | near | CortexKvStoreFailure (Prometheus); MimirKvStoreFailure (Prometheus) |
| D23 | exact | CortexIngesterTsdbWalWritesFailing (Prometheus); MimirIngesterTsdbWalWritesFailed (Prometheus) |
| D24 | exact | CortexIngesterTsdbHeadCompactionFailing (Prometheus); MimirIngesterTsdbHeadCompactionFailed (Prometheus) |
| D25 | exact | CortexStore-gatewayBucketSyncFailure (Prometheus); MimirStoreGatewayHasNotSyncedBucket (Prometheus) |
| D26 | near | CortexCompactorHasNotRunCompaction (Prometheus); MimirCompactorNotRunningCompaction (Prometheus) |
| D27 | exact | CortexAlertmanagerRingCheckFailing (Prometheus); MimirAlertmanagerRingCheckFailing (Prometheus) |
| D28 | near | CortexRulerTooManyFailedPushes (Prometheus); MimirRulerTooManyFailedPushes (Prometheus) |
| D29 | exact | CortexAlertmanagerStatePersistFailing (Prometheus); MimirAlertmanagerPersistStateFailing (Prometheus) |
| D30 | exact | CortexAlertmanagerConfigSyncFailing (Prometheus); MimirAlertmanagerSyncConfigsFailing (Prometheus) |
| D31 | mixed | CouchdbFileDescriptorsHigh (Prometheus); JvmFileDescriptorsExhaustion (Prometheus); PythonFileDescriptorsExhaustion (Prometheus) |
| D32 | near | CouchdbReplicatorConnectionOwnerCrashing (Prometheus); CouchdbReplicatorConnectionWorkerCrashing (Prometheus) |
| D33 | near | CouchdbRequestLatencyCritical (Prometheus); CouchdbRequestLatencyHigh (Prometheus) |
| D34 | near | ContainerHighCpuUtilization (Prometheus); ContainerLowCpuUtilization (Prometheus) |
| D35 | near | ContainerHighMemoryUsage (Prometheus); ContainerLowMemoryUsage (Prometheus) |
| D36 | near | ElasticsearchClusterRed (Prometheus); ElasticsearchClusterYellow (Prometheus) |
| D37 | near | ElasticsearchHeapUsageTooHigh (Prometheus); ElasticsearchHeapUsageWarning (Prometheus) |
| D38 | near | ElasticsearchDiskOutOfSpace (Prometheus); ElasticsearchDiskSpaceLow (Prometheus) |
| D39 | exact | ElasticsearchRelocatingShardsTooLong (Prometheus); ElasticsearchRelocatingShards (Prometheus) |
| D40 | exact | ElasticsearchInitializingShardsTooLong (Prometheus); ElasticsearchInitializingShards (Prometheus) |
| D41 | near | EnvoyHighDownstreamHttp5xxErrorRate (Prometheus); EnvoyHighDownstreamHttp4xxErrorRate (Prometheus) |
| D42 | near | EnvoyHighClusterUpstream5xxErrorRate (Prometheus); EnvoyHighClusterUpstream4xxErrorRate (Prometheus) |
| D43 | near | EnvoySslCertificateExpired (Prometheus); EnvoySslCertificateExpiringSoon (Prometheus) |
| D44 | near | EtcdHighFsyncDurationsCritical (Prometheus); EtcdHighFsyncDurations (Prometheus) |
| D45 | near | EtcdHighNumberOfFailedGrpcRequestsCritical (Prometheus); EtcdHighNumberOfFailedGrpcRequestsWarning (Prometheus) |
| D46 | near | EtcdHighNumberOfFailedHttpRequestsCritical (Prometheus); EtcdHighNumberOfFailedHttpRequestsWarning (Prometheus) |
| D47 | near | FluxKustomizationFailure (Prometheus); FluxHelmreleaseFailure (Prometheus) |
| D48 | near | FluxSourceIssue (Prometheus); FluxImageIssue (Prometheus) |
| D49 | near | FreeswitchSessionsCritical (Prometheus); FreeswitchSessionsWarning (Prometheus) |
| D50 | near | GrafanaAlloyOpentelemetryExporterFailingToSendData (Prometheus); GrafanaAlloyOpentelemetryReceiverRefusingData (Prometheus) |
| D51 | near | MimirIngesterReachingSeriesLimitCritical (Prometheus); MimirIngesterReachingSeriesLimitWarning (Prometheus) |
| D52 | near | MimirIngesterReachingTenantsLimitCritical (Prometheus); MimirIngesterReachingTenantsLimitWarning (Prometheus) |
| D53 | near | MimirGoThreadsTooHighCritical (Prometheus); MimirGoThreadsTooHighWarning (Prometheus) |
| D54 | exact | MimirCompactorNeverRunCompactionCritical (Prometheus); MimirCompactorNeverRunCompactionWarning (Prometheus) |
| D55 | near | MimirGossipMembersCountTooHigh (Prometheus); MimirGossipMembersCountTooLow (Prometheus) |
| D56 | near | TempoLiveStoreUnhealthy (Prometheus); TempoMetricsGeneratorUnhealthy (Prometheus); TempoDistributorUnhealthy (Prometheus) |
| D57 | near | TempoCompactionTooManyOutstandingBlocksCritical (Prometheus); TempoCompactionTooManyOutstandingBlocksWarning (Prometheus) |
| D58 | near | TempoLiveStorePartitionLagCritical (Prometheus); TempoBlockBuilderPartitionLagCritical (Prometheus); TempoMetricsGeneratorPartitionLagCritical (Prometheus); TempoLiveStorePartitionLagWarning (Prometheus) |
| D59 | near | ProviderFailedBecauseNet_versionFailed (Prometheus); ProviderFailedBecauseGetGenesisFailed (Prometheus); ProviderFailedBecauseNet_versionTimeout (Prometheus); ProviderFailedBecauseGetGenesisTimeout (Prometheus) |
| D60 | near | StoreConnectionVerySlow (Prometheus); StoreConnectionSlow (Prometheus) |
| D61 | near | HaproxyHighHttp4xxErrorRateBackend (Prometheus); HaproxyHighHttp5xxErrorRateBackend (Prometheus); HaproxyHighHttp4xxErrorRateServer (Prometheus); HaproxyHighHttp5xxErrorRateServer (Prometheus); HaproxyHighHttp4xxErrorRateBackend(v1) (Prometheus); HaproxyHighHttp5xxErrorRateBackend(v1) (Prometheus); HaproxyHighHttp4xxErrorRateServer(v1) (Prometheus); HaproxyHighHttp5xxErrorRateServer(v1) (Prometheus) |
| D62 | near | HaproxyServerResponseErrors (Prometheus); HaproxyServerResponseErrors(v1) (Prometheus) |
| D63 | near | HaproxyServerConnectionErrors (Prometheus); HaproxyServerConnectionErrors(v1) (Prometheus) |
| D64 | near | HaproxyRetryHigh (Prometheus); HaproxyRetryHigh(v1) (Prometheus) |
| D65 | exact | HaproxyServerHealthcheckFailure (Prometheus); HaproxyServerHealthcheckFailure(v1) (Prometheus) |
| D66 | near | HostFileDescriptorsLimitCritical (Prometheus); HostFileDescriptorsLimitWarning (Prometheus) |
| D67 | near | IpmiTemperatureSensorCritical (Prometheus); IpmiTemperatureSensorWarning (Prometheus) |
| D68 | near | IpmiFanSpeedSensorCritical (Prometheus); IpmiFanSpeedSensorWarning (Prometheus) |
| D69 | near | IpmiVoltageSensorCritical (Prometheus); IpmiVoltageSensorWarning (Prometheus) |
| D70 | near | IpmiCurrentSensorCritical (Prometheus); IpmiCurrentSensorWarning (Prometheus) |
| D71 | near | IpmiPowerSensorCritical (Prometheus); IpmiPowerSensorWarning (Prometheus) |
| D72 | near | IstioHighTotalRequestRate (Prometheus); IstioLowTotalRequestRate (Prometheus) |
| D73 | near | IstioHigh4xxErrorRate (Prometheus); IstioHigh5xxErrorRate (Prometheus) |
| D74 | near | JaegerQueryServiceHighErrorRate (Prometheus); JaegerServiceDiscoveryErrors (Prometheus) |
| D75 | near | JaegerQueryServiceSlowResponses (Prometheus); JaegerSlowSingleTraceRetrieval (Prometheus) |
| D76 | near | JuniperCriticalBandwidthUsage1gib (Prometheus); JuniperWarningBandwidthUsage1gib (Prometheus) |
| D77 | near | KubernetesNodeMemoryPressure (Prometheus); KubernetesNodeDiskPressure (Prometheus); KubernetesNodeNetworkUnavailable (Prometheus); KubernetesNodeNotReady (Prometheus) |
| D78 | near | KubernetesClientCertificateExpiresSoon (Prometheus); KubernetesClientCertificateExpiresNextWeek (Prometheus) |
| D79 | near | LokiProcessTooManyRestarts (Prometheus); PrometheusTooManyRestarts (Prometheus) |
| D80 | near | LonghornVolumeFaulted (Prometheus); LonghornVolumeDegraded (Prometheus) |
| D81 | near | MemcachedConnectionLimitApproaching(>95%) (Prometheus); MemcachedConnectionLimitApproaching(>80%) (Prometheus) |
| D82 | near | MongodbReplicationStatus8 (Prometheus); MongodbReplicationStatus3 (Prometheus); MongodbReplicationStatus6 (Prometheus); MongodbReplicationStatus9 (Prometheus); MongodbReplicationStatus10 (Prometheus) |
| D83 | near | MongodbWiredtigerReadTicketsExhausted (Prometheus); MongodbWiredtigerWriteTicketsExhausted (Prometheus) |
| D84 | near | NetdataHighCpuUsage (Prometheus); NetdataCpuStealNoisyNeighbor (Prometheus) |
| D85 | near | NginxHighHttp4xxErrorRate (Prometheus); NginxHighHttp5xxErrorRate (Prometheus) |
| D86 | near | OpensearchDiskHighWatermarkReached (Prometheus); OpensearchDiskLowWatermarkReached (Prometheus) |
| D87 | near | OpensearchIsRed (Prometheus); OpensearchIsYellow (Prometheus) |
| D88 | near | OpenstackExporterDown (Prometheus); OpentelemetryCollectorDown (Prometheus); SnmpTargetDown (Prometheus) |
| D89 | near | OracleDbTablespaceFull(>95%) (Prometheus); OracleDbTablespaceReachingCapacity(>85%) (Prometheus) |
| D90 | near | OracleDbSessionsReachingLimit(>85%) (Prometheus); OracleDbProcessesReachingLimit(>85%) (Prometheus) |
| D91 | near | PgbouncerServerConnectionSaturationCritical (Prometheus); PgbouncerServerConnectionSaturationWarning (Prometheus) |
| D92 | near | ProcessExporterHighMemoryUsage (Prometheus); ProcessExporterHighSwapUsage (Prometheus) |
| D93 | near | ProcessExporterFileDescriptorsExhausted (Prometheus); ProcessExporterHighFileDescriptorUsage (Prometheus) |
| D94 | near | PveNodeDown (Prometheus); PveVm/ctDown (Prometheus) |
| D95 | near | PveStorageAlmostFull (Prometheus); PveStorageFillingUp (Prometheus) |
| D96 | near | PulsarSubscriptionVeryHighNumberOfBacklogEntries (Prometheus); PulsarSubscriptionHighNumberOfBacklogEntries (Prometheus) |
| D97 | near | PulsarTopicVeryLargeBacklogStorageSize (Prometheus); PulsarTopicLargeBacklogStorageSize (Prometheus) |
| D98 | exact | RabbitmqInstanceTooManyConnections (Prometheus); RabbitmqTooManyConnections (Prometheus) |
| D99 | near | RabbitmqNoConsumer (Prometheus); RabbitmqNoQueueConsumer (Prometheus) |
| D100 | near | SmartDeviceTemperatureCritical (Prometheus); SmartDeviceTemperatureOverTripValue (Prometheus); SmartDeviceTemperatureWarning (Prometheus); SmartDeviceTemperatureNearingTripValue (Prometheus) |
| D101 | near | SolrDiskSpaceVeryLow (Prometheus); SolrDiskSpaceLow (Prometheus) |
| D102 | near | SolrReplicationErrors (Prometheus); SolrQueryErrors (Prometheus) |
| D103 | near | SslCertificateRevoked (Prometheus); SslCertificateOcspStatusUnknown (Prometheus) |
| D104 | near | ThanosCompactBucketHighOperationFailures (Prometheus); ThanosStoreBucketHighOperationFailures (Prometheus) |
| D105 | near | ThanosCompactIsDown (Prometheus); ThanosQueryIsDown (Prometheus); ThanosReceiveIsDown (Prometheus); ThanosRuleIsDown (Prometheus); ThanosSidecarIsDown (Prometheus); ThanosStoreIsDown (Prometheus); ThanosBucketReplicateIsDown (Prometheus) |
| D106 | near | ThanosQueryHttpRequestQueryErrorRateHigh (Prometheus); ThanosQueryHttpRequestQueryRangeErrorRateHigh (Prometheus); ThanosReceiveHttpRequestErrorRateHigh (Prometheus) |
| D107 | near | ThanosQueryInstantLatencyHigh (Prometheus); ThanosQueryRangeLatencyHigh (Prometheus); ThanosReceiveHttpRequestLatencyHigh (Prometheus) |
| D108 | near | ThanosQueryGrpcServerErrorRate (Prometheus); ThanosRuleGrpcErrorRate (Prometheus); ThanosStoreGrpcErrorRate (Prometheus) |
| D109 | near | TraefikHighHttp4xxErrorRateBackend (Prometheus); TraefikHighHttp5xxErrorRateBackend (Prometheus) |
| D110 | near | TraefikHighHttp4xxErrorRateService (Prometheus); TraefikHighHttp5xxErrorRateService (Prometheus) |
| D111 | near | TraefikCertificateExpiringImminently (Prometheus); TraefikCertificateExpiringSoon (Prometheus) |
| D112 | near | VllmRequestErrors (Prometheus); VllmHighAbortRatio (Prometheus) |

## Questions for owners

Your legacy monitoring is a requirements document. These answers are the requirements: record them next to the new rule (an annotation, a runbook line or a ticket) so the next migration doesn't have to rediscover them.

| Alert | Ask | About | Context |
|---|---|---|---|
| ApacheDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApacheWorkersLoad | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApacheResponseTimeTooHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApacheRestart | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkJobIsNotRunning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkTaskmanagerHeapMemoryHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkJobmanagerHeapMemoryHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkNoTaskmanagersRegistered | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkAllTaskSlotsUsed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkJobRestartIncreasing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkCheckpointFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkCheckpointDurationHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkTaskBackpressured | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkTaskHighBackpressureTime | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkTaskmanagerGcTimeHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FlinkNoRecordsProcessed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkWorkerMemoryExhausted | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkExecutorHighDiskSpill | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkNoAliveWorkers | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkExecutorAllTasksFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkTooManyWaitingApps | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkWorkerCoresExhausted | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkExecutorHighGcTime | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| SparkExecutorHighTaskFailureRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApcUpsLowBatteryVoltage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApcUpsHighTemperature | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApcUpsBatteryNearlyEmpty | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApcUpsLessThan15MinutesOfBatteryTimeRemaining | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApcUpsAcInputOutage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ApcUpsHighLoad | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdServiceNotSynced | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdServiceUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdApplicationSyncFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdClusterConnectionError | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdGitFetchFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdHighGrpcErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdRepoServerTooManyPendingRequests | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdRepoServerSlowGitOperations | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ArgocdApplicationControllerSlowReconciliation | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsEc2HighCpuUtilization | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsRdsHighCpuUtilization | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsRdsLowFreeStorageSpace | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsRdsHighDatabaseConnections | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsAlbUnhealthyTargets | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsAlbHigh5xxErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudwatchExporterScrapeError | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudwatchExporterSlowScrape | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudwatchApiHighRequestRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsSqsQueueMessagesVisible | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsSqsMessageAgeTooOld | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsAlbHighTargetResponseTime | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AwsLambdaHighErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AzureApiReadRateLimitApproaching | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AzureApiWriteRateLimitApproaching | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| AzureExporterSlowCollection | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxProbeFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxProbeHttpFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxProbeHttpFailure | UNASSIGNED: find an owner | magic | threshold 199: ask the owner why 199, and record the reason |
| BlackboxProbeLowUptime | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxSlowProbe | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxProbeSlowHttp | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxProbeSlowPing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxSslCertificateWillExpireVerySoon | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxSslCertificateExpired | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxConfigurationReloadFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| BlackboxSslCertificateWillExpireSoon | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CaddyReverseProxyDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CaddyHighHttp4xxErrorRateService | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CaddyHighHttp5xxErrorRateService | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraHintsCount | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraNodeDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraConnectionTimeoutsTotal(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraStorageExceptions(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraTombstoneDump(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestUnavailableWrite(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestUnavailableRead(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestWriteFailure(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestReadFailure(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraCompactionTaskPending | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraViewwriteLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraCommitlogPendingTasks(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraCompactionExecutorBlockedTasks(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraFlushWriterBlockedTasks(criteo) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraRepairPendingTasks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraRepairBlockedTasks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraCacheHitRateKeyCache | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraAuthenticationFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraNodeIsUnavailable | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraConnectionTimeoutsTotal(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraStorageExceptions(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraTombstoneDump(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestUnavailableWrite(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestUnavailableRead(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestWriteFailure(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraClientRequestReadFailure(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraManyCompactionTasksArePending | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraCommitlogPendingTasks(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraCompactionExecutorBlockedTasks(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CassandraFlushWriterBlockedTasks(instaclustr) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephOsdDown(>=10%) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephMonitorQuorumAtRisk | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephOsdDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephMonitorDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephMonitorLowSpace | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephOsdNearFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephOsdReweighted | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgBackfillFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephMonitorClockSkew | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephHealthError | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgIncomplete | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgUnavailable | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephOsdFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephDaemonCrashDetected | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephMdsUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephHealthWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephHighOsdLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgInconsistent | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgActivationLong | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPoolNearFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPoolBackfillFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgNotScrubbed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPgNotDeepScrubbed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephSlowOps | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CephPoolFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| Cert-managerAbsent | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| Cert-managerCertificateNotReady | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| Cert-managerHittingAcmeRateLimits | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| Cert-managerCertificateExpiringSoon | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentUnreachableNodes | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentUnreachableHealthEndpoints | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumOperatorExhaustedIpamIps | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentHighDeniedRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentConntrackTableFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentNatTableFull | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumClustermeshRemoteClusterNotReady | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumClustermeshRemoteClusterFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumKvstoremeshRemoteClusterNotReady | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumKvstoremeshRemoteClusterFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumKvstoremeshSyncErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentFailingControllers | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentEndpointFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentEndpointRegenerationFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentEndpointUpdateFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentMapOperationFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentBpfMapPressure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentConntrackFailedGarbageCollection | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentHighDropRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentPolicyMapPressure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentPolicyImportErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentPolicyImplementationDelay | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumNode-localHighIdentityAllocation | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumClusterHighIdentityAllocation | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumOperatorLowAvailableIpamIps | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumOperatorIpamInterfaceCreationRateHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentApiErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumHubbleLostEvents | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumHubbleHighDnsErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentEndpointCreateFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CiliumAgentKubernetesClientErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseNodeDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseNoAvailableReplicas | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseNoLiveReplicas | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseInterserverConnectionIssues | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseZookeeperConnectionIssues | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseMemoryUsageCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseMemoryUsageWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseDiskSpaceCriticalOnDefault | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseDiskSpaceLowOnDefault | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseTooManyPartsPerPartition | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseHighNetworkUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseHighTcpConnections | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseReplicaErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseReadonlyReplica | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseReplicatedDataLoss | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseZookeeperHardwareException | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseDistributedRejectedInserts | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseReplicationLag | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseRejectedInsertQueries | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseDelayedInsertQueries | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseDiskSpaceLowOnBackups | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseAuthenticationFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClickhouseAccessDeniedErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudflareLoadBalancerPoolUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudflareHttp5xxErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudflareHttp4xxErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudflareHighThreatCount | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudflareHighRequestRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgInstanceDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgReplicaNotStreaming | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgReplicationLag(>5m) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgInactiveReplicationSlot | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgWalArchivingFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgWalSegmentsWaitingForArchive(>10) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgInstanceFenced | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CloudnativepgMetricsCollectionErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerMainLoopStalled | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerClusterNotSafeToAutoscale | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerNodeCountNearMaximum(>80%) | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerNodeGroupAtMaximumSize | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerNodeGroupUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerUnschedulablePods | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerFailedScale-up | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ClusterAutoscalerErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ConsulMissingMasterNode | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ConsulAgentUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ConsulServiceHealthcheckFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ConsulHasNoRaftLeader | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ConsulExporterQueryFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsForwardPluginServfailRateCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsPanicCount | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsHighQueryLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsServfailErrorRateCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsForwardPluginHighLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsForwardAllUpstreamsBroken | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsServfailErrorRateHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsForwardPluginServfailRateHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CorednsForwardUpstreamHealthcheckFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexNotConnectedToAlertmanager | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexAlertmanagerStateReplicationFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexRulerMissedEvaluations | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexCompactorHasNotUploadedBlocks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexNotificationsAreBeingDropped | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexNotificationErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexIngesterUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexFrontendQueriesStuck | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexRequestErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexKvStoreFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexQuery-schedulerQueriesStuck | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexIngesterHasNotShippedBlocks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexIngesterTsdbWalCorrupted | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexIngesterTsdbWalWritesFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexIngesterTsdbHeadCompactionFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexStore-gatewayBucketSyncFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexCompactorHasNotRunCompaction | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexAlertmanagerRingCheckFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexRulerTooManyFailedPushes | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexAlertmanagerStatePersistFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexRuntimeConfigReloadFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexAlertmanagerConfigSyncFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CortexRulerConfigurationReloadFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbNodeDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbAtomMemoryUsageCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbOpenOsFilesCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbFileDescriptorsHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbOpenDatabasesCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| Couchdb5xxErrorRatioHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbTemporaryViewReadRateCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorManagerDied | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorQueueProcessDied | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorReaderProcessDied | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorFailedToStart | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicationClusterUnstable | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbCriticalLogEntries | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorJobsCrashing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorConnectionOwnerCrashing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorConnectionWorkerCrashing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbRequestLatencyCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbMangoQueriesScanningTooManyDocs | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbMangoQueriesFailedDueToInvalidIndex | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbMangoDocsExaminedHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicationReadFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| Couchdb4xxErrorRateHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbReplicatorJobsPending | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| CouchdbRequestLatencyHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanDropletDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanDatabaseDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanKubernetesClusterDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanLoadBalancerDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanAccountNotActive | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanLoadBalancerNoBackends | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanFloatingIpNotAssigned | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanActiveIncidents | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanExporterCollectionErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanDropletLimitApproaching | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| DigitaloceanMonthlySpendHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerKilled | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerAbsent | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerHighCpuUtilization | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerHighThrottleRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerHighLowChangeCpuUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerLowCpuUtilization | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerHighMemoryUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerLowMemoryUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerVolumeUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ContainerUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EbpfExporterNoEnabledConfigs | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EbpfExporterProgramNotAttached | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EbpfExporterDecoderErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchClusterRed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHealthyNodes | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHealthyDataNodes | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHighCpuUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHeapUsageTooHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHeapUsageWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchDiskOutOfSpace | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchDiskSpaceLow | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchUnassignedShards | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchClusterYellow | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchRelocatingShardsTooLong | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchInitializingShardsTooLong | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchPendingTasks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchNoNewDocuments | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHighIndexingLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHighIndexingRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHighQueryRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHighQueryLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchHighThreadPoolRejectionRatio | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchCircuitBreakerTripped | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchRelocatingShards | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ElasticsearchInitializingShards | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyServerNotLive | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighMemoryUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyGlobalDownstreamConnectionsOverflowing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyDownstreamConnectionsOverflowing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighDownstreamHttp5xxErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyClusterMembershipEmpty | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighClusterUpstream5xxErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyClusterCircuitBreakerTripped | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyNoHealthyUpstream | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighDownstreamHttp4xxErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyClusterMembershipDegraded | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighClusterUpstreamConnectionFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighClusterUpstreamRequestTimeoutRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyClusterHealthCheckFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighDownstreamRequestTimeoutRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyHighClusterUpstream4xxErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyClusterOutlierDetectionEjectionsActive | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoySslCertificateExpired | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoyListenerSslConnectionErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EnvoySslCertificateExpiringSoon | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdNoLeader | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdInsufficientMembersForQuorum | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHighFsyncDurationsCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHighFsyncDurations | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHighCommitDurations | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdDatabaseHighFragmentationRatio | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdInsufficientMembers | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHighNumberOfFailedGrpcRequestsCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHighNumberOfFailedHttpRequestsCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHighNumberOfLeaderChanges | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHighNumberOfFailedGrpcRequestsWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdGrpcRequestsSlow | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdGrpcRequestsSlow | UNASSIGNED: find an owner | magic | threshold 0.15: ask the owner why 0.15, and record the reason |
| EtcdHighNumberOfFailedHttpRequestsWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHttpRequestsSlow | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdHttpRequestsSlow | UNASSIGNED: find an owner | magic | threshold 0.15: ask the owner why 0.15, and record the reason |
| EtcdMemberCommunicationSlow | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdMemberCommunicationSlow | UNASSIGNED: find an owner | magic | threshold 0.15: ask the owner why 0.15, and record the reason |
| EtcdHighNumberOfFailedProposals | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdPeerCommunicationFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdDatabaseQuotaLowSpace | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| EtcdExcessiveDatabaseGrowth | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ExternalSecretsSecretstoreNotReady | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ExternalSecretsClustersecretstoreNotReady | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ExternalSecretsExternalsecretNotReady | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ExternalSecretsPushsecretNotReady | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| ExternalSecretsProviderApiErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FluxKustomizationFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FluxHelmreleaseFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FluxSourceIssue | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FluxImageIssue | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FreeswitchDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FreeswitchSessionsCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| FreeswitchSessionsWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabGitalyCpuThrottled | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabGitalyResourceExhausted | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabGitalyCircuitBreakerTripped | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabGitalyHighGrpcErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabGitalyHighRpcLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabGitalyAuthenticationFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabPumaWorkersNotRunning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabHighMemoryUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabRubyHeapFragmentation | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabPumaHighQueuedConnections | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabDatabaseConnectionPoolSaturation | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabDatabaseConnectionPoolDeadConnections | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabDatabaseConnectionPoolWaiting | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabHighFileDescriptorUsage | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabPumaHighThreadPoolUtilization | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabPumaNoAvailablePoolCapacity | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabHighHttpErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabHighHttpRequestLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabSidekiqJobsFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabSidekiqQueueTooLarge | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabSidekiqHighJobCompletionTime | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabSidekiqHighQueueLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabCiPipelineCreationSlow | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabCiPipelineFailuresIncreasing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabRackUncaughtErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabVersionMismatch | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabRubyThreadsSaturated | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabSidekiqQueueNotDraining | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabCiRunnerAuthenticationFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabWorkhorseHighErrorRate | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabWorkhorseHighLatency | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GitlabWorkhorseHighIn-flightRequests | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoGcCpuFractionHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoMemoryUsageHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoHeapObjectsCountHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoHeapIn-useGrowing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoMemoryLeak | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoStackMemoryHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoGoroutineCountHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoGcDurationHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoThreadCountHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GoGoroutineSpike | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| StackdriverExporterScrapeError | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| StackdriverExporterSlowScrape | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| StackdriverExporterScrapeErrorsIncreasing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| StackdriverExporterScrapeStale | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| StackdriverExporterHighApiCalls | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GrafanaAlloyServiceDown | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GrafanaAlloyOpentelemetryExporterFailingToSendData | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GrafanaAlloyOpentelemetryReceiverRefusingData | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GrafanaAlloyUnhealthyComponents | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GrafanaAlloySlowComponentEvaluations | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GrafanaAlloyClusterNotConverging | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| GrafanaAlloyClusterNodeUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorNotRunningCompaction | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRulerMissedEvaluations | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirMemoryMapAreasTooHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterReachingSeriesLimitCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterReachingTenantsLimitCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterInstanceHasNoTenants | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterReachingSeriesLimitWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterReachingTenantsLimitWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorHasRunOutOfDiskSpace | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterHasUnshippedBlocks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirReachingTcpConnectionsLimit | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRequestErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirSchedulerQueriesStuck | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirKvStoreFailure | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirDistributorInflightRequestsHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterTsdbHeadCompactionFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterTsdbHeadTruncationFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterTsdbCheckpointCreationFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterTsdbCheckpointDeletionFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterTsdbWalWritesFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirStoreGatewayHasNotSyncedBucket | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirBucketIndexNotUpdated | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorNotCleaningUpBlocks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorHasConsecutiveFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorHasNotUploadedBlocks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRulerTooManyFailedPushes | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRulerTooManyFailedQueries | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRulerFailedRingCheck | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirAlertmanagerSyncConfigsFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirAlertmanagerRingCheckFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirAlertmanagerStateMergeFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirAlertmanagerReplicationFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirAlertmanagerPersistStateFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirGoThreadsTooHighCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterNotShippingBlocks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterTsdbWalCorrupted | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorNeverRunCompactionCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCacheRequestErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRulerInstanceHasNoRuleGroups | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngestedDataTooFarInTheFuture | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirStoreGatewayTooManyFailedOperations | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRingMembersMismatch | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirIngesterTsdbWalTruncationFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirStoreGatewayNoSyncedTenants | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorSkippedBlocks | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirAlertmanagerInitialSyncFailed | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirAlertmanagerInstanceHasNoTenants | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirGossipMembersCountTooHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirGossipMembersCountTooLow | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirGoThreadsTooHighWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirCompactorNeverRunCompactionWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRequestLatencyHigh | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirRequestLatencyHigh | UNASSIGNED: find an owner | magic | threshold 2.5: ask the owner why 2.5, and record the reason |
| MimirInconsistentRuntimeConfig | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| MimirBadRuntimeConfig | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoLiveStoreUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoMetricsGeneratorUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoCompactionsFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoPollsFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoTenantIndexFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoNoTenantIndexBuilders | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoTenantIndexTooOld | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoBlockListRisingQuickly | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoCompactionTooManyOutstandingBlocksCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoDistributorUsageTrackerErrors | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoMetricsGeneratorProcessorUpdatesFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoMetricsGeneratorCollectionsFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoDistributorKafkaProduceFailures | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoLiveStoreAllOwnersLagging | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoLiveStorePartitionLagCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoLiveStorePartitionsUnowned | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoBlockBuilderPartitionLagCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoBackendSchedulerJobsFailing | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoMetricsGeneratorPartitionLagCritical | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoBlockBuildersPartitionsMismatch | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoDistributorUnhealthy | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoCompactionTooManyOutstandingBlocksWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoMetricsGeneratorServiceGraphsDroppingSpans | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoMemcachedErrorsElevated | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |
| TempoLiveStorePartitionLagWarning | UNASSIGNED: find an owner | no-owner | no owner label, and no Alertmanager config was supplied (--alertmanager) to resolve its route |

_...and 747 more. Use --json or --csv-out for the full list._

## OpenTelemetry naming reference used in this report

A small built-in table of common host, system and HTTP metrics. **It is not exhaustive**, and the OpenTelemetry semantic conventions keep evolving: verify each mapping against the semantic conventions version and the receivers (for example hostmetrics, kubeletstats, k8s_cluster) you actually deploy.

| Found in your alerts | Family | OTel equivalent | Note |
|---|---|---|---|
| up | Prometheus scrape | (no equivalent) | 'up' exists only for scraped targets; with OTLP push there is no up series, so use an absence or heartbeat check instead |
| container_cpu_usage_seconds_total | cAdvisor | container.cpu.time [s] | kubeletstats receiver |
| container_memory_working_set_bytes | cAdvisor | container.memory.working_set [By] | kubeletstats receiver |
| process_resident_memory_bytes | Prometheus client library | process.memory.usage [By] | - |
| http_requests_total | Prometheus client library | http.server.request.duration (histogram count) [s] | request counts come from the duration histogram's count |
| http_request_duration_seconds_bucket, http_request_duration_seconds_count | Prometheus client library | http.server.request.duration [s] | status code becomes http.response.status_code |
| node_cpu_seconds_total | Prometheus node_exporter | system.cpu.time [s] or system.cpu.utilization [1] | split by cpu.mode |
| node_load1 | Prometheus node_exporter | system.cpu.load_average.1m/5m/15m | - |
| node_memory_MemAvailable_bytes, node_memory_MemTotal_bytes, node_memory_MemFree_bytes, node_memory_SwapFree_bytes, node_memory_SwapTotal_bytes | Prometheus node_exporter | system.memory.usage [By] or system.memory.utilization [1] | split by system.memory.state |
| node_filesystem_avail_bytes, node_filesystem_size_bytes | Prometheus node_exporter | system.filesystem.usage [By] or system.filesystem.utilization [1] | free/used/reserved split by the state attribute |
| node_disk_io_time_seconds_total | Prometheus node_exporter | system.disk.io_time [s] | - |
| node_network_receive_bytes_total, node_network_transmit_bytes_total | Prometheus node_exporter | system.network.io [By] | split by network.io.direction |
| node_network_receive_errs_total, node_network_transmit_errs_total | Prometheus node_exporter | system.network.errors / system.network.dropped | - |
| node_boot_time_seconds | Prometheus node_exporter | system.uptime [s] | boot timestamp vs uptime duration: the expression changes |
| jvm_memory_used_bytes | JVM (Micrometer / jmx_exporter) | jvm.memory.used [By] | - |
| kube_pod_container_status_restarts_total | kube-state-metrics | k8s.container.restarts | k8s_cluster receiver |

| Label key | Alerts using it | Typical OTel attribute | Note |
|---|---|---|---|
| cluster | 8 | k8s.cluster.name | - |
| container | 9 | k8s.container.name | - |
| env | 1 | deployment.environment | deployment.environment.name in newer semantic conventions |
| host | 2 | host.name | - |
| instance | 131 | service.instance.id or host.name | OTel-to-Prometheus exporters still emit 'instance' (from service.instance.id), with different values |
| job | 170 | service.name | OTel-to-Prometheus exporters set 'job' from service.namespace/service.name |
| namespace | 34 | k8s.namespace.name | - |
| node | 6 | k8s.node.name or host.name | - |
| pod | 37 | k8s.pod.name | - |
| server | 11 | host.name | - |
| service | 4 | service.name | - |
| version | 1 | service.version | - |
| zone | 6 | cloud.availability_zone | - |

If the new backend is Prometheus-compatible, OTel names are translated again on the way in: dots become underscores, unit suffixes are added (`system.cpu.utilization` is typically `system_cpu_utilization_ratio`, `http.server.request.duration` becomes `http_server_request_duration_seconds`), `service.name` becomes `job`, `service.instance.id` becomes `instance`, and other resource attributes may only appear on `target_info` unless you promote them. Write the new rules against the names your backend actually stores.

## Methodology

1. **Read.** Each exported file is parsed locally: JSON with the Python standard library, YAML with a small built-in reader for the subset that rule files use. Recording rules are counted and skipped.
2. **Normalise.** Every alert definition becomes one row: name, source, severity (mapped onto critical/high/medium/low/info; bare numbers stay unknown because tools disagree on their order), owner and route, threshold, and the metric names and label keys referenced in its query.
3. **Route.** Prometheus rules are walked through the Alertmanager routing tree using each rule's static labels (honouring `continue`, mute and active time intervals, and inhibit rules). Grafana rules use the rule's contact point; Datadog monitors use the @-handles in the message; CSV rows use the owner and notify columns.
4. **Flag.** Ten heuristics, listed in the summary. Magic thresholds are numbers that are not round defaults (for example 92 or 7.5, but not 90 or 0.95). Duplicates are matched on the normalised query and threshold (exact) or on the same query shape or 90%+ text similarity within the same metric set (near). Staleness uses modification timestamps where the export has them.
5. **Suggest.** drop: disabled or muted, an exact duplicate of a better-owned copy, or old + unowned + low severity. fix: anything that breaks under OTel naming, units or no-data handling, has no owner, or has a near-duplicate to merge. keep: everything else, with any questions to record.
6. **Rank.** "Prove these first" sorts the alerts that are not dropped by severity, then by route (pager, other named route, catch-all or owner only, none).

## Limitations

- It reads definitions, not history. It cannot tell whether an alert ever fired or was acted on, which is the strongest keep/drop signal. Pull firing history from your current tool before you decide.
- The YAML reader handles the subset rule files use; anchors, aliases, tags and merge keys are refused. Convert such files to JSON first (for example `yq -o=json`, or `kubectl get prometheusrules -A -o json`).
- Alertmanager routing is evaluated with each rule's static labels only. Labels that come from the series at runtime (such as `instance` or `job`) are unknown, so matchers on them are treated as empty.
- Grafana notification policies and mute timing definitions are separate objects and are not in the rule export. Datadog downtimes are separate objects (`GET /api/v1/downtime`) and are not read.
- The OTel mapping table is deliberately small and not exhaustive. Legacy CSV rows are matched by keywords, which is approximate.
- Metric names and label keys are extracted with pattern matching, not a full PromQL or Datadog query parser. Unusual queries may be read incompletely.
- Prometheus rule files carry no timestamps. Use your Git history (for example `git log --follow`) to judge their age.
- Magic-threshold, duplicate and stale detection are heuristics. The owner decides.

## Files not read

These files were skipped, so the inventory above is incomplete.

| File | Reason |
|---|---|
| awesome-prometheus-alerts/dist/rules\zookeeper\cloudflare-kafka-zookeeper-exporter.yml | no alert definitions recognised; is this the right input type (Prometheus rules)? |

---

Next step: take the "Prove these first" list into your parallel run, and get an answer from each owner for every question above before the old platform is switched off.

If you want an independent second pair of eyes before cutover, AspectIQ offers a fixed-scope Observability Cutover Check: https://aspectiqops.com/cutover-check
