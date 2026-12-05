
import time
import statistics


def measure_mean_time(func, runs=10):
    """Measure the mean execution time of a function."""
    times = []

    for _ in range(runs):
        start = time.perf_counter()
        func()
        end = time.perf_counter()
        times.append((end - start) * 1000)

    return statistics.mean(times)


if __name__ == "__main__":
    def sample_task():
        sum(range(100000))

    mean_time = measure_mean_time(sample_task)
    print(f"Mean execution time: {mean_time:.4f} ms")
