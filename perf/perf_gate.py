
import sys


def check_performance(mean_time, baseline):
    allowed_limit = baseline * 1.20

    print(f"Current mean time: {mean_time:.4f} ms")
    print(f"Baseline mean time: {baseline:.4f} ms")
    print(f"Allowed limit: {allowed_limit:.4f} ms")

    if mean_time > allowed_limit:
        print("PERFORMANCE GATE FAILED: Mean time is more than 20% worse.")
        return False

    print("PERFORMANCE GATE PASSED.")
    return True


if __name__ == "__main__":
    current_mean = float(sys.argv[1])
    baseline_mean = float(sys.argv[2])

    if not check_performance(current_mean, baseline_mean):
        sys.exit(1)
