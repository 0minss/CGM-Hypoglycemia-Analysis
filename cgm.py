"""Summarize one midnight-aligned 5-minute grid. None denotes a gap."""
from collections import Counter
from math import isfinite
from statistics import fmean, pstdev


def episodes(grid, threshold):
    """Yield (start hour, duration in minutes) for qualifying runs."""
    start = None
    for i, value in enumerate([*grid, None]):
        if value is not None and value < threshold:
            if start is None:
                start = i
        elif start is not None:
            minutes = (i - start) * 5
            if 15 <= minutes <= 500:
                yield (start // 12) % 24, minutes
            start = None


def summarize(grid):
    grid = list(grid)
    valid = [x for x in grid if x is not None]
    if not valid or any(not isfinite(x) or x <= 0 for x in valid):
        raise ValueError("Expected positive finite measurements or None for gaps")
    mean = fmean(valid)
    result = {"mean": mean, "cv_pct": 100 * pstdev(valid) / mean}
    for limit in (70, 54):
        result[f"tbr{limit}_pct"] = 100 * sum(x < limit for x in valid) / len(valid)
        runs = list(episodes(grid, limit))
        result[f"events{limit}"] = len(runs)
        result[f"start_hours{limit}"] = dict(Counter(h for h, _ in runs))
    result["risk"] = result["tbr70_pct"] >= 4 or result["tbr54_pct"] >= 1
    return result


if __name__ == "__main__":
    print("Stable", summarize([120] * 288))
    print("Variable", summarize(([50] * 3 + [190] * 3 + [120] * 30) * 8))
