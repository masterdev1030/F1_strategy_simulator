def secs_to_lap_time(seconds) -> str:
    if seconds < 0:
        return f"-{secs_to_lap_time(-seconds)}"
    mins = int(seconds) // 60
    secs = seconds - mins * 60
    if mins > 0:
        return f"{mins}:{secs:06.3f}"
    return f"{secs:.3f}"


def lap_time_to_secs(time_str) -> float:
    if ':' in time_str:
        parts = time_str.split(':')
        return int(parts[0]) * 60 + float(parts[1])
    return float(time_str)


def format_gap(gap) -> str:
    if gap < 0:
        return f"-{format_gap(-gap)}"
    if gap >= 60:
        mins = int(gap) // 60
        secs = gap - mins * 60
        return f"+{mins}:{secs:06.3f}"
    return f"+{gap:.3f}s"


def format_interval(interval) -> str:
    if interval <= 0:
        return "LEADER"
    return f"+{interval:.3f}"
