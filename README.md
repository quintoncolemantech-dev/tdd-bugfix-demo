# Test-driven bug fix: business-day deadlines

A deadline helper returned Saturdays and holidays. The tests were written first, failed against the old code, and pass after the fix.

[![tests](https://github.com/quintoncolemantech-dev/tdd-bugfix-demo/actions/workflows/tests.yml/badge.svg)](https://github.com/quintoncolemantech-dev/tdd-bugfix-demo/actions/workflows/tests.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

![Demo](docs/demo.gif)

## The bug
`next_business_day()` just added one day, so a Friday deadline landed on Saturday and Christmas Eve rolled into Christmas.

## How it was fixed
1. Wrote 6 tests describing the right behavior: weekends, fixed federal holidays, and holidays passed in by the caller (such as Thanksgiving).
2. Ran them against the old code: **4 failed, 2 passed**.
3. Changed the function to keep stepping forward until it reaches a business day.
4. Reran: **6 passed**. CI runs the same tests on every push.

## Run it
```bash
pip install -r requirements-dev.txt
pytest -v
```

## License
MIT
