
import json
import os
import sys


def check_performance(current_file, baseline_file):

    with open(current_file, encoding="utf-8") as file:
        current = json.load(file)

    with open(baseline_file, encoding="utf-8") as file:
        baseline = json.load(file)

    thresholds = {
        "p95": float(os.getenv("P95_THRESHOLD", "10")),
        "p99": float(os.getenv("P99_THRESHOLD", "20")),
        "peak_memory": float(os.getenv("MEMORY_THRESHOLD", "15")),
    }

    labels = {
        "p95": "P95 latency",
        "p99": "P99 latency",
        "peak_memory": "Peak memory",
    }

    passed = True

    for metric, threshold in thresholds.items():

        current_value = current[metric]
        baseline_value = baseline[metric]

        allowed = baseline_value * (1 + threshold / 100)

        print(f"\n{labels[metric]}:")
        print(f"Current: {current_value:.4f}")
        print(f"Baseline: {baseline_value:.4f}")
        print(f"Allowed limit: {allowed:.4f}")

        if current_value > allowed:
            print(f"FAILED: Increase exceeds {threshold}%")
            passed = False
        else:
            print("PASSED")

    if not passed:
        print("\nPERFORMANCE GATE FAILED.")
        return False

    print("\nPERFORMANCE GATE PASSED.")
    return True


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print(
            "Usage: python perf/perf_gate.py "
            "current.json baseline.json"
        )
        sys.exit(1)

    if not check_performance(sys.argv[1], sys.argv[2]):
        sys.exit(1)
