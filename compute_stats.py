"""Compute study statistics from alert-archaeology JSON output.

Usage:
  python -I compute_stats.py raw/report.json <corpus_dist_rules_dir> > stats.json

Reads only the tool's JSON and (for two cross-checks) the corpus YAML files as text.
Standard library only.
"""
import collections
import json
import os
import re
import sys

report_path, rules_dir = sys.argv[1], sys.argv[2]
d = json.load(open(report_path, encoding="utf-8"))
A = d["alerts"]
N = len(A)


def rel(path):
    p = path.replace("\\", "/")
    return "dist/rules/" + p.split("dist/rules/", 1)[1] if "dist/rules/" in p else os.path.basename(p)


def pct(n, base=N):
    return round(100.0 * n / base, 1) if base else 0.0


def has(a, code):
    return any(f["code"] == code for f in a["flags"])


def flags(a, code):
    return [f for f in a["flags"] if f["code"] == code]


flag_counts = collections.Counter()
for a in A:
    for c in {f["code"] for f in a["flags"]}:
        flag_counts[c] += 1

# OTel naming / semantic-convention flags: metric-name flag OR label-rename flag
otel_any = [a for a in A if has(a, "OTEL_METRIC") or has(a, "LABEL_RENAME")]
otel_metric = [a for a in A if has(a, "OTEL_METRIC")]
label_rename = [a for a in A if has(a, "LABEL_RENAME")]
label_rename_no_instance = [
    a for a in label_rename
    if any(not part.strip().startswith("instance ->") for f in flags(a, "LABEL_RENAME") for part in f["detail"].split(";"))
]

# Top metric names flagged (counted once per rule)
metric_counter = collections.Counter()
metric_target = {}
for a in A:
    seen = set()
    for f in flags(a, "OTEL_METRIC"):
        for part in f["detail"].split(";"):
            if "->" in part:
                src, dst = [x.strip() for x in part.split("->", 1)]
                if src not in seen:
                    metric_counter[src] += 1
                    seen.add(src)
                metric_target[src] = dst

# Label renames (counted once per rule)
label_counter = collections.Counter()
label_target = {}
for a in A:
    seen = set()
    for f in flags(a, "LABEL_RENAME"):
        for part in f["detail"].split(";"):
            if "->" in part:
                src, dst = [x.strip() for x in part.split("->", 1)]
                if src not in seen:
                    label_counter[src] += 1
                    seen.add(src)
                label_target[src] = dst

unit = [a for a in A if has(a, "UNIT")]
unit_kinds = collections.Counter()
for a in A:
    for f in flags(a, "UNIT"):
        for m in re.finditer(r"inside the query \(([^)]*)\)", f["detail"]):
            unit_kinds["in-query conversion " + m.group(1)] += 1
        if "is a percentage" in f["detail"]:
            unit_kinds["percent threshold vs OTel 0-1 utilization"] += 1
        if "milliseconds" in f["detail"] or " ms" in f["detail"]:
            unit_kinds["milliseconds vs seconds"] += 1

no_owner = [a for a in A if has(a, "NO_OWNER")]
no_owner_label = [a for a in A if not a["owner"]]

with_threshold = [a for a in A if a["threshold"]]

# Reason annotations: the tool's REASON_KEYS are threshold_reason, reason, rationale, why.
# The JSON does not carry annotations, so cross-check the corpus text for those keys.
reason_key_hits = 0
comment_lines_before_alert = 0
comment_threshold_rationale = 0
for root, _, files in os.walk(rules_dir):
    for fn in files:
        if not fn.endswith((".yml", ".yaml")):
            continue
        txt = open(os.path.join(root, fn), encoding="utf-8").read()
        reason_key_hits += len(re.findall(r"^\s+(threshold_reason|reason|rationale|why)\s*:", txt, re.M))
        lines = txt.split("\n")
        for i, line in enumerate(lines):
            if re.match(r"\s*- alert:", line):
                j, block = i - 1, []
                while j >= 0 and re.match(r"\s*#", lines[j]):
                    block.append(lines[j].strip("# \t"))
                    j -= 1
                text = " ".join(block).strip()
                if text:
                    comment_lines_before_alert += 1
                    if re.search(r"threshold|default|adjust|tune|baseline", text, re.I):
                        comment_threshold_rationale += 1

magic = [a for a in A if has(a, "MAGIC_THRESHOLD")]
no_data = [a for a in A if has(a, "NO_DATA")]
no_data_fix = [a for a in A if any(f["code"] == "NO_DATA" and f["action"] == "fix" for f in a["flags"])]
no_data_info = [a for a in A if any(f["code"] == "NO_DATA" and f["action"] == "info" for f in a["flags"])]
dup = [a for a in A if has(a, "DUPLICATE")]
dup_groups = collections.defaultdict(list)
for a in A:
    if a["duplicate_group"]:
        dup_groups[a["duplicate_group"]].append(a)
exact_dup = [a for a in A if any(f["code"] == "DUPLICATE" and "exact duplicate" in f["detail"] for f in a["flags"])]
near_dup = [a for a in A if any(f["code"] == "DUPLICATE" and "near-duplicate" in f["detail"] for f in a["flags"])]

# Rules with any migration-relevant flag (everything except NO_OWNER, which is expected for templates)
migration_flags = {"OTEL_METRIC", "LABEL_RENAME", "UNIT", "NO_DATA", "MAGIC_THRESHOLD", "DUPLICATE", "SCHEDULE"}
any_migration = [a for a in A if any(f["code"] in migration_flags for f in a["flags"])]
breaking = {"OTEL_METRIC", "LABEL_RENAME", "UNIT"}
any_breaking = [a for a in A if any(f["code"] in breaking for f in a["flags"])]

# Rules where no metric extracted matched a known exporter family in the tool's table
no_metric_flag = N - len(otel_metric)

# Known extraction issue (see method.md): upper-case PromQL keywords
upper_kw = [a for a in A if re.search(r"\b(BY|ON|WITHOUT|IGNORING|GROUP_LEFT|GROUP_RIGHT)\s*\(", a["query"])]
# Threshold picked from a "> 0" guard clause while another non-zero comparison exists
cmp_re = re.compile(r"(>=|<=|==|!=|>|<)\s*(-?(?:\d+\.?\d*|\.\d+))")
guard_thr = []
for a in A:
    if a["threshold_value"] == 0.0:
        others = [float(m.group(2)) for m in cmp_re.finditer(a["query"]) if float(m.group(2)) != 0.0]
        if others:
            guard_thr.append(a["name"])

node_rules = [a for a in A if any(m.startswith("node_") for m in a["metrics"])]
node_rules_flagged = [a for a in node_rules if has(a, "OTEL_METRIC")]
job_value_selector = [a for a in A if re.search(r'\bjob\s*(=~|=|!=|!~)\s*"', a["query"])]
up_rules = [a for a in A if "up" in a["metrics"]]
absent_rules = [a for a in A if "absent(" in a["query"]]
absent_up_rules = [a for a in A if re.search(r"absent\(\s*up\b", a["query"])]

by_source_file =collections.Counter(os.path.basename(os.path.dirname(a["file"].replace("\\", "/"))) for a in A)
exporters_with_otel = sorted({os.path.basename(os.path.dirname(a["file"].replace("\\", "/"))) for a in otel_metric})

out = {
    "tool": "%s %s" % (d["tool"], d["version"]),
    "tool_generated_at": d["generated_at"],
    "input_files": len(d["inputs"]),
    "files_not_read": [{"file": rel(x["file"]), "reason": x["reason"]} for x in d["files_not_read"]],
    "rules_parsed": N,
    "rules_failed_to_parse": 0,
    "service_directories": len(by_source_file),
    "severity": d["summary"]["severity"],
    "tool_summary_flags": d["summary"]["flags"],
    "suggestions": d["summary"]["suggestions"],
    "otel_naming_any": {"n": len(otel_any), "pct": pct(len(otel_any)),
                        "definition": "OTEL_METRIC or LABEL_RENAME flag"},
    "otel_metric_name": {"n": len(otel_metric), "pct": pct(len(otel_metric)),
                         "exporter_dirs": exporters_with_otel},
    "label_rename": {"n": len(label_rename), "pct": pct(len(label_rename))},
    "label_rename_excluding_instance_only": {"n": len(label_rename_no_instance),
                                             "pct": pct(len(label_rename_no_instance))},
    "top_metrics_flagged": [{"metric": m, "otel": metric_target[m], "rules": n}
                            for m, n in metric_counter.most_common(10)],
    "distinct_metrics_flagged": len(metric_counter),
    "label_renames": [{"label": k, "otel": label_target[k], "rules": n} for k, n in label_counter.most_common()],
    "unit_trap": {"n": len(unit), "pct": pct(len(unit)), "kinds": dict(unit_kinds.most_common())},
    "no_owner_flag": {"n": len(no_owner), "pct": pct(len(no_owner))},
    "no_owner_label": {"n": len(no_owner_label), "pct": pct(len(no_owner_label))},
    "threshold_present": {"n": len(with_threshold), "pct": pct(len(with_threshold))},
    "threshold_reason_annotations_in_corpus": reason_key_hits,
    "threshold_without_recorded_reason": {"n": len(with_threshold) - min(reason_key_hits, len(with_threshold)),
                                          "pct": pct(len(with_threshold) - min(reason_key_hits, len(with_threshold)))},
    "rules_with_yaml_comment_block_directly_above": {"n": comment_lines_before_alert,
                                                     "pct": pct(comment_lines_before_alert)},
    "rules_whose_comment_mentions_threshold_default_adjust_tune_baseline": {
        "n": comment_threshold_rationale, "pct": pct(comment_threshold_rationale)},
    "magic_threshold": {"n": len(magic), "pct": pct(len(magic))},
    "no_data": {"n": len(no_data), "pct": pct(len(no_data)),
                "silent_with_changing_names_fix": len(no_data_fix), "alerts_on_absence_info": len(no_data_info)},
    "duplicate": {"n": len(dup), "pct": pct(len(dup)), "groups": len(dup_groups),
                  "exact": len(exact_dup), "near": len(near_dup),
                  "groups_whose_members_differ_in_threshold_or_severity": sum(
                      1 for m in dup_groups.values()
                      if len({a["threshold"] for a in m}) > 1 or len({a["severity"] for a in m}) > 1)},
    "schedule": flag_counts.get("SCHEDULE", 0),
    "stale": flag_counts.get("STALE", 0),
    "disabled": flag_counts.get("DISABLED", 0),
    "any_breaking_flag_metric_label_unit": {"n": len(any_breaking), "pct": pct(len(any_breaking))},
    "any_migration_flag_excluding_owner": {"n": len(any_migration), "pct": pct(len(any_migration))},
    "only_no_owner_flag": sum(1 for a in A if {f["code"] for f in a["flags"]} == {"NO_OWNER"}),
    "no_metric_in_tool_map": {"n": no_metric_flag, "pct": pct(no_metric_flag)},
    "node_exporter_rules": {"n": len(node_rules), "flagged_otel_metric": len(node_rules_flagged)},
    "rules_with_job_value_selector": len(job_value_selector),
    "rules_using_up": len(up_rules),
    "rules_using_absent": len(absent_rules),
    "rules_using_absent_up": len(absent_up_rules),
    "known_issue_uppercase_promql_keywords": {"rules": len(upper_kw), "names": [a["name"] for a in upper_kw]},
    "known_issue_threshold_from_guard_clause": {"rules": len(guard_thr), "names": guard_thr},
}
json.dump(out, sys.stdout, indent=2)
print()
