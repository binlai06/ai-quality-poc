# story-refinement: does the skill beat a plain prompt?

Date: 2026-12-27
Story under test: `docs/examples/US-FAKE-1.md` (a fictional story with 12 planted problems)
Answer key: `evals/US-FAKE-1.answer-key.md`

## Method

Three runs of the same review task on the same story, with the same model (Sonnet).

| Run | Setup |
|---|---|
| Skill 1 | `story-analyst` agent in the repo, which loads the `story-refinement` skill. Scored from the run's summary, not its full text |
| Skill 2 | A second run with the skill, scored from the full output |
| No skill | A session in an empty folder outside the repo, started with skills turned off (`claude --model sonnet --disable-slash-commands`). The session confirmed it had no skills. Prompt: "Review the user story in US-FAKE-1.md before we design tests. List the questions to ask the product owner and draft the acceptance criteria." |

The no-skill prompt deliberately did not mention Given/When/Then, INVEST, assumptions, test levels or priorities.

A first attempt at the no-skill run was discarded: the skill was also installed as a synced plugin outside the repo, so it loaded anyway. The output followed the skill's format exactly, which is how this was noticed.

## Planted problems found

| # | Planted problem | Skill 1 | Skill 2 | No skill |
|---|---|---|---|---|
| 1 | "easy and fast" is untestable | yes | yes | yes |
| 2 | "too late" has no cut-off | yes | yes | yes |
| 3 | Fee: amount, charging, display | yes | yes | yes |
| 4 | Limit on reschedules | yes | yes | yes |
| 5 | Slot fills up before confirmation | yes | yes | yes |
| 6 | Which order states are eligible | yes | yes | yes |
| 7 | Time zone and daylight saving | partial | partial | yes |
| 8 | App and website vs mobile | yes | yes | yes |
| 9 | Who may reschedule | yes | yes | yes |
| 10 | Notifications to customer and driver | partial | yes | yes |
| 11 | Slots depend on delivery area | not visible | yes | yes |
| 12 | No negative cases in the criteria | partial | partial | partial |
| | **Clearly found** | **8** | **10** | **11** |

## Behaviour

| | Skill 1 | Skill 2 | No skill |
|---|---|---|---|
| Questions for the product owner | 16 | 15 | 24 |
| Acceptance criteria | 15 | 12 | 21 |
| Every criterion labelled confirmed or assumption | yes | yes | no |
| Criteria linked to the question that settles them | yes | yes | no |
| Business rules decided inside criteria without a label | none seen | none seen | at least 5 |
| Ideas added to the criteria beyond the story | none | none | yes |
| Verdict, INVEST check, test level, priority | yes | yes | no |
| Questioned a rule the story states clearly | yes | no | yes |

The five unlabelled rules in the no-skill run: local time shown for the delivery address (AC-5), the current slot not selectable (AC-6), the fee charged only after success (AC-10), the old slot released (AC-12), and a full slot giving an error (AC-14). Its own questions (Q11, Q24, Q3, Q13, Q12) leave each of these open.

## Conclusion

- **Discovery is about the same with or without the skill.** The plain model found as many planted problems, and slightly more. The difference is within run-to-run variation: the two skill runs alone differed by two problems.
- **The skill's value is discipline that can be audited.** Every criterion says whether it is confirmed or an assumption, and points to the question that settles it. Scope stays fixed, ideas outside it are listed separately, and the product owner gets fewer questions.
- That is a smaller claim than "the skill finds more problems", and it is the one the data supports.

## Findings to act on later

1. Over-questioning: two of three runs questioned the stated 2-hour slot windows. Consider a rule such as "ask only about what a stated rule leaves open, never whether it is correct".
2. Question volume: 15 to 24 questions is a lot for one story. Consider asking the skill to rank them and mark the blocking ones.
3. The no-skill run included useful test-design notes (boundaries around the cut-off, daylight-saving days, concurrency). The skill has no place for them.
4. Problem 12 was only partly found by all three runs. The skill could name "negative cases missing" as an explicit check.

## Limits

- One no-skill run and two skill runs, on one fictional story. Treat small differences as noise.
- Skill 1 was scored from a summary, so its "not visible" entries may be covered in the full text.
- A hook that makes replies terse was active in the sessions, which can distort length and tone. Only what each run finds was compared.
- The answer key and its scoring were written by the same author as the skill, so the scoring is a starting point, not an independent standard.
- Scoring was done by hand.

## Next

Repeat each run three times and compare averages before changing the skill. Score the format properties (labels present, questions linked) with a script, so only the coverage scoring stays manual.
