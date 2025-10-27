import json
import time
from pathlib import Path
from typing import Iterator
from datasketch import HyperLogLog

def get_ips_from_log(path: Path) -> Iterator[str]:
    """
    Returns IP addresses from the 'remote_addr' field for each JSON line.
    Incorrect lines/JSON are skipped.
    """
    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            ip = obj.get("remote_addr")
            if ip:
                yield ip

def exact_unique_count(ips: list[str]) -> int:
    """Calculates the precise number of unique elements."""
    return len(set(ips))

def hll_unique_count(ips: list[str], p: int = 14) -> float:
    """
    Calculates the approximate unique element count using the HyperLogLog algorithm.
    p determines the accuracy.
    """
    hll = HyperLogLog(p=p)
    for ip in ips:
        # Items must be encoded to bytes for HyperLogLog
        hll.update(ip.encode("utf-8"))
    return float(hll.count())


if __name__ == "__main__":
    # Define a mock log file path for demonstration
    log_path = Path("lms-stage-access.log")

    # NOTE: This file must exist with JSON log data for the script to run correctly.
    # Mock data assumption for demonstration:
    # ips = list(get_ips_from_log(log_path)) 
    
    # Using mock data since the log file is not present in the environment
    mock_ips = ['192.168.1.1', '10.0.0.5', '192.168.1.1', '172.16.0.2', '10.0.0.5', '192.168.1.1']
    ips = mock_ips
    
    # --- Exact Count Timing ---
    t0 = time.perf_counter()
    exact = exact_unique_count(ips)
    t1 = time.perf_counter()

    # --- HLL Count Timing ---
    t2 = time.perf_counter()
    approx = hll_unique_count(ips, p=14)
    t3 = time.perf_counter()

    exact_sec = t1 - t0
    hll_sec = t3 - t2

    print("Comparison Results:")
    # Formatting for alignment
    print("                      Exact Count   HyperLogLog")
    print(f"Unique Elements{' '*15}{float(exact):>12,.1f}{float(approx):>13,.1f}")
    print(f"Execution Time (sec.){' '*9}{exact_sec:>12.2f}{hll_sec:>13.2f}")
