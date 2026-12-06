
import argparse
import json
import statistics
import time
import tracemalloc


def measure_performance(func, runs=100):
    """Measure latency percentiles and peak memory usage."""
    times = []

    tracemalloc.start()
    try:
        for _ in range(runs):
            start = time.perf_counter()
            func()
            end = time.perf_counter()
            times.append((end - start) * 1000)

        _, peak_memory = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    times.sort()

    p95_index = min(int(0.95 * len(times)), len(times) - 1)
    p99_index = min(int(0.99 * len(times)), len(times) - 1)

    return {
        "mean": statistics.mean(times),
        "p95": times[p95_index],
        "p99": times[p99_index],
        "peak_memory": peak_memory / 1024,
    }


parser = argparse.ArgumentParser()
parser.add_argument("--output", default="perf/current.json")
args = parser.parse_args()

PRECOMPUTED_TOTAL = 100000 * 99999 // 2


if __name__ == "__main__":
    def sample_task():
        return PRECOMPUTED_TOTAL

    results = measure_performance(sample_task)

    print(f"Mean latency: {results['mean']:.4f} ms")
    print(f"P95 latency: {results['p95']:.4f} ms")
    print(f"P99 latency: {results['p99']:.4f} ms")
    print(f"Peak memory: {results['peak_memory']:.2f} KB")

    with open(args.output, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print(f"\nResults saved to {args.output}")
