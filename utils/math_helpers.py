def clamp(val, lo, hi):
    return max(lo, min(hi, val))


def lerp(a, b, t):
    return a + (b - a) * t


def gaussian_noise(rng, mean=0.0, std=1.0):
    return rng.gauss(mean, std)


def moving_average(values, window=5):
    if len(values) < window:
        return values[:]
    result = []
    for i in range(len(values)):
        start = max(0, i - window // 2)
        end = min(len(values), i + window // 2 + 1)
        result.append(sum(values[start:end]) / (end - start))
    return result


def percentage_diff(a, b):
    if b == 0:
        return 0
    return (a - b) / b * 100
