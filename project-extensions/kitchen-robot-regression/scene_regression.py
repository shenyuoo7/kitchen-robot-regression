"""Compare paired RoboCasa rollout results and identify scene regressions."""
import argparse
import json
from pathlib import Path


def _index(rows):
    indexed = {}
    for row in rows:
        name, layout, style, seed, budget = (
            row[key] for key in ("env_name", "layout_id", "style_id", "seed", "step_budget")
        )
        if not isinstance(name, str) or not name:
            raise ValueError("env_name must be a nonempty RoboCasa task name")
        if any(type(value) is not int or value < 0 for value in (layout, style, seed)):
            raise ValueError("layout_id, style_id and seed must be nonnegative integers")
        if type(budget) is not int or budget < 1 or type(row["success"]) is not bool:
            raise ValueError("step_budget must be positive and success must be boolean")
        key = (name, layout, style, seed, budget)
        if key in indexed:
            raise ValueError(f"duplicate rollout for {key}")
        indexed[key] = row
    return indexed


def compare_runs(baseline, candidate):
    first, second = _index(baseline), _index(candidate)
    if not first:
        raise ValueError("at least one baseline rollout is required")
    if first.keys() != second.keys():
        raise ValueError(f"unmatched rollouts {sorted(first.keys() ^ second.keys())}")

    grouped = {}
    for key in sorted(first):
        task, layout, style, seed, budget = key
        before, after = first[key], second[key]
        if before.get("initial_state_id") != after.get("initial_state_id"):
            raise ValueError(f"initial state identifiers differ for {key}")
        group = grouped.setdefault((task, layout, style, budget), {
            "env_name": task, "layout_id": layout, "style_id": style, "step_budget": budget,
            "n": 0, "baseline_success": 0, "candidate_success": 0,
            "regressions": [], "improvements": [],
        })
        group["n"] += 1
        group["baseline_success"] += before["success"]
        group["candidate_success"] += after["success"]
        if before["success"] and not after["success"]:
            group["regressions"].append({"seed": seed, "video": after.get("video")})
        if not before["success"] and after["success"]:
            group["improvements"].append(seed)
    return list(grouped.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    candidate = json.loads(args.candidate.read_text(encoding="utf-8"))
    print(json.dumps(compare_runs(baseline, candidate), indent=2))


if __name__ == "__main__":
    main()
