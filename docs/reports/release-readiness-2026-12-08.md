# Release readiness: main, 2026-12-08

## Verdict
`ci/release_gate.py` printed `Verdict: APPROVED_WITH_KNOWN_RISKS` and exited with code 0. This is GO with risks.

## Gate table (script output)
| gate | result | reason |
|---|---|---|
| lint | PASS | ruff check and ruff format are clean |
| tests | PASS | 106 passed, 21 xfailed |
| traceability | PASS | every story has a passing test |
| leaks | PASS | no leftover qa- data |

## Own re-run
- `.venv/bin/python -m pytest -n auto -m "not race"` gave `106 passed, 21 xfailed in 11.81s`.
- No "RBP bug D" warning (issue #26) appeared in that run.
- The three leak curl checks printed nothing.
- `ruff check .` printed "All checks passed!". `ruff format --check .` printed "47 files already formatted".
- Of the 21 xfails, 2 are UI tests and 19 are API tests.

## CI
The last 5 main runs: 4 success and 1 cancelled. The cancelled run is #34, which a newer push superseded. The latest run, #36 on 2026-12-01, succeeded.

## Known bugs (open issues, xfail strict, raises=AssertionError)
The numbers come from the `pytest -rx` output.
- #1: login returns 500 on a malformed body.
- #2: proxy GET, PUT and DELETE on /api/room/{id} return 500. The UI reservation page is blank (BOOK-1).
- #3: the proxy returns 500 for an invalid token.
- #4: GET of an unknown room returns 500 instead of 404.
- #7: availability misses partial overlaps (BOOK-1, BOOK-2).
- #8: malformed requests return 500 instead of 400 (BOOK-1, BOOK-2).
- #26: concurrent POST /room can return another request's room (RBP bug D). Its race test is excluded from the gate (`-m "not race"`) and is marked strict=False. This is the only xfail that is not strict.

## Decisions for the user
- Accept the risks above for release, or name blocking issues. Then rerun with `--blocking-issues N`.
- The UI booking test (bug #2) will leave orphan bookings once it starts passing. A TODO in the test records this.
- UI tests ran against local RBP only. The backup environment was not used.
