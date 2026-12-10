# Release readiness: main (827dcac), 2026-12-09

## Verdict
`ci/release_gate.py` printed `Verdict: BLOCKED` and exited with code 1.
Reason printed by the script: `gate tests failed: 1 failed (first: tests/ui/test_availability_search.py::test_search_range_around_booking_hides_booked_room_only[chromium])`.

The verdict is the script's. It is not changed by the reruns below.

## Gate table (script output)
| gate | result | reason |
|---|---|---|
| lint | PASS | ruff check and ruff format are clean |
| tests | FAIL | 1 failed (first: tests/ui/test_availability_search.py::test_search_range_around_booking_hides_booked_room_only[chromium]) |
| traceability | PASS | every story has a passing test |
| leaks | PASS | no leftover qa- data |

## Rerun of the failing test (does not change the verdict)
- Full suite, my own run right after the gate: `.venv/bin/python -m pytest -n auto -m "not race"` gave `106 passed, 21 xfailed in 10.70s`. The test passed in it.
- The failing test alone, serially (`-n0`), 3 times: `1 passed` each time.
- Classification (rules in .claude/agents/github-issues.md): not deterministic, so not a plain app bug. It is flaky. I cannot tell test problem from app flakiness, because the gate output does not keep the failure message. Hypothesis, not proven: the test books seed room 1 in a parallel UI run, and other UI/API tests also use room 1 or the same windows.
- No "RBP bug D" warning (issue #26) was seen in my run.

## Other checks
- `ruff check .`: All checks passed. `ruff format --check .`: 47 files already formatted.
- Leak curl checks (rooms, subjects, guest names): all three printed nothing.
- Markers: every xfail in tests/api/test_rooms.py and tests/ui is strict=True with raises=AssertionError, except the race test for #26 (strict=False, excluded by `-m "not race"`).
- CI on main: the last 5 runs are 4 success and 1 cancelled (superseded). The latest run, for 827dcac, succeeded.
- Working tree clean apart from this report and docs/reports/release-verdict.json.

## Known bugs (21 xfailed, numbers from pytest -rx output)
All 7 GitHub issues are open and labelled `bug`. The issue titles give the impact. I have not assigned severity, because the issues carry no severity label.
- #1: login returns 500 on a missing or malformed body (2 xfails).
- #2: proxy GET, PUT and DELETE on /api/room/{id} return 500. The UI reservation page is blank (BOOK-1). 4 xfails, 1 of them UI.
- #3: proxy returns 500 for an invalid token (1 xfail).
- #4: GET of an unknown or deleted room returns 500 instead of 404 (2 xfails).
- #7: availability search and /booking/unavailable miss partial overlaps (BOOK-1, BOOK-2). 8 xfails, 1 of them UI.
- #8: malformed requests return 500 instead of 400 (BOOK-1, BOOK-2). 4 xfails.
- #26: concurrent POST /room can return another request's room. Race test only, excluded from the gate.

The 21 xfails split 19 API and 2 UI. All are unchanged from the 2026-12-08 report, and no strict xfail started passing.

## Comparison with 2026-12-08
Same commit content for tests (106 passed, 21 xfailed). The prior verdict was APPROVED_WITH_KNOWN_RISKS. The difference is one flaky gate failure on the first run.

## Decisions for the user
1. Investigate the flaky UI test (BOOK-2, room 1 shared across parallel tests). This needs a test change, so it goes to fe-automation after your approval. I would also ask for the gate to keep the failure message.
2. Or accept the flake as a known risk and rerun the gate. Rerunning until green is not something I do on my own. Tell me if you want a rerun and I will quote that result as a second, separate run.
3. Accept the 7 open bugs for release, or name blocking issues (`--blocking-issues N`).
4. Open note from before: the UI booking test (bug #2) will leave orphan bookings once it starts passing. A TODO in the test records this.
