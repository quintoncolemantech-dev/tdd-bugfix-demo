"""Business-day helpers used to compute filing deadlines (demo code)."""
from datetime import date, timedelta

# Fixed-date U.S. federal holidays used by this demo. Holidays that move
# (for example Thanksgiving) are passed in by the caller.
FIXED_HOLIDAYS = {(1, 1), (6, 19), (7, 4), (11, 11), (12, 25)}


def is_business_day(d: date, extra_holidays: frozenset = frozenset()) -> bool:
    return d.weekday() < 5 and (d.month, d.day) not in FIXED_HOLIDAYS and d not in extra_holidays


def next_business_day(d: date, extra_holidays: frozenset = frozenset()) -> date:
    """Return the first business day strictly after d."""
    d += timedelta(days=1)
    while not is_business_day(d, extra_holidays):
        d += timedelta(days=1)
    return d

