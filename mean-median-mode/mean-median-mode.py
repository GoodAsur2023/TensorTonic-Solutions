from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    arr = np.array(x, dtype=float)

    mean = float(np.mean(arr))
    median = float(np.median(arr))

    counts = Counter(x)
    max_freq = max(counts.values())

    mode = float(min(val for val, freq in counts.items() if freq == max_freq))

    return {
        "mean": mean,
        "median": median,
        "mode": mode,
    }
    pass