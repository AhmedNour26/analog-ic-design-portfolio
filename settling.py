from math import log, pi


def settling_ns(bandwidth_mhz, error=0.01):
    """Settling time for a single real pole and an instantaneous step."""
    if bandwidth_mhz <= 0 or not 0 < error < 1:
        raise ValueError("Expected positive bandwidth and a fractional error in (0, 1)")
    return -1000 * log(error) / (2 * pi * bandwidth_mhz)


if __name__ == "__main__":
    target_ns, observed_ns, bandwidth_mhz = 100, 165.28, 5.399
    estimate = settling_ns(bandwidth_mhz)
    needed = bandwidth_mhz * estimate / target_ns
    assert abs(settling_ns(needed) - target_ns) < 1e-9
    print(f"Single-pole bandwidth for 100 ns: {needed:.3f} MHz")
    print(f"Estimated 1% settling time: {estimate:.2f} ns")
    print(f"Reported settling minus estimate: {observed_ns - estimate:.2f} ns")
    print(f"Reported settling minus target: {observed_ns - target_ns:.2f} ns")
