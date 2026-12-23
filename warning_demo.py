"""Five-minute synthetic signals. No clinical files or fitted weights."""
from statistics import fmean, median, pstdev, quantiles


def features(x):
    """Sixteen features from a complete historical window."""
    if len(x) < 6:
        raise ValueError("Need at least 30 minutes")
    avg, sd = fmean(x), pstdev(x)
    q1, _, q3 = quantiles(x, method="inclusive")
    diff = [b - a for a, b in zip(x, x[1:])]
    center = (len(x) - 1) / 2
    slope = sum((i - center) * v for i, v in enumerate(x))
    slope /= sum((i - center) ** 2 for i in range(len(x)))
    return dict(mean=avg, std=sd, min=min(x), max=max(x), median=median(x),
                q25=q1, q75=q3, range=max(x)-min(x), first=x[0], last=x[-1],
                delta=x[-1]-x[0], slope=slope, diff_mean=fmean(diff),
                diff_std=pstdev(diff), cv=sd/avg, mean_last30=fmean(x[-6:]))


def windows(grid, hours, history=24):
    if hours not in (2, 4, 8) or history < 6:
        raise ValueError("Invalid horizon or history")
    horizon = 12 * hours
    for t in range(history, len(grid) - horizon + 1):
        past, future = grid[t-history:t], grid[t:t+horizon]
        if None in past or None in future:
            continue
        yield features(past), int(min(future) < 70)


def evaluate(rows, threshold):
    if not rows or not any(y for _, y in rows):
        raise ValueError("Recall needs positive windows")
    alarms = [y for score, y in rows if score >= threshold]
    return dict(recall=sum(alarms)/sum(y for _, y in rows),
                alarm_rate=len(alarms)/len(rows),
                precision=sum(alarms)/len(alarms) if alarms else None)


def select(validation, target=0.8):
    if not validation or not 0 < target <= 1:
        raise ValueError("Need validation data and a target in (0, 1]")
    # Lower thresholds can only add alarms for this fixed scoring rule.
    for threshold in sorted({score for score, _ in validation}, reverse=True):
        if evaluate(validation, threshold)["recall"] >= target:
            return threshold
    raise ValueError("No feasible threshold")


def scores(signal, hours):
    return [(-x["mean_last30"], y) for x, y in windows(signal, hours)]


if __name__ == "__main__":
    validation = ([125]*96 + list(range(124, 59, -2)) + [110]*40)*2
    test = ([115]*110 + list(range(114, 57, -3)) + [105]*42)*2
    for h in (2, 4, 8):
        cutoff = select(scores(validation, h))
        print("Synthetic", h, "hours", cutoff, evaluate(scores(test, h), cutoff))
