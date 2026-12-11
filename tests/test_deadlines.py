from datetime import date
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from deadlines import next_business_day, is_business_day


def test_weekday_to_next_weekday():
    assert next_business_day(date(2026, 12, 8)) == date(2026, 12, 9)      # Tue -> Wed


def test_friday_rolls_to_monday():
    assert next_business_day(date(2026, 12, 11)) == date(2026, 12, 14)    # Fri -> Mon


def test_saturday_rolls_to_monday():
    assert next_business_day(date(2026, 12, 12)) == date(2026, 12, 14)    # Sat -> Mon


def test_skips_christmas():
    assert next_business_day(date(2026, 12, 24)) == date(2026, 12, 28)    # Thu -> (Fri holiday, weekend) -> Mon


def test_skips_holiday_passed_in():
    thanksgiving = frozenset({date(2026, 11, 26)})
    assert next_business_day(date(2026, 11, 25), thanksgiving) == date(2026, 11, 27)


def test_is_business_day():
    assert is_business_day(date(2026, 12, 14))
    assert not is_business_day(date(2026, 12, 13))   # Sunday
    assert not is_business_day(date(2026, 7, 4))     # holiday
