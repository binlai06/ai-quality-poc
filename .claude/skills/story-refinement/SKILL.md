---
name: story-refinement
description: Refines a user story before any test is written. Finds ambiguities and missing rules, lists the questions to ask the product owner, and drafts testable acceptance criteria in Given/When/Then. Use when a story has no or weak acceptance criteria, or when asked to review, refine or clarify a story or requirement. Do not use it to write tests or code, or to invent business rules.
---

# Story refinement

Turn a raw user story into a reviewed story that a tester can design tests from.
The aim is to find problems while they are cheap to fix, before any test or code exists.

## Core rules

1. Never invent a business rule. A missing cut-off time, fee or limit is a question for the
   product owner, not something to fill in.
2. Separate what the story states from what you assume. Label every criterion `CONFIRMED`
   (stated in the story or notes) or `ASSUMPTION` (needs the owner's answer).
3. Accept clear rules. Do not question what is already precise.
4. Every acceptance criterion must be observable: a tester can say pass or fail.
5. Keep the story's scope. Suggest extra features only as a separate note, never in the criteria.

## Steps

1. **Read** the story, its notes and any linked context. Note roles, goal, stated rules.
2. **Check the story** against INVEST: Independent, Negotiable, Valuable, Estimable, Small,
   Testable. Give one line per failed letter, with the reason.
3. **Find ambiguities.** For each one, give a type and a precise question:
   - Missing rule (a number, limit, state or permission is not defined)
   - Untestable wording (words such as fast, easy, user-friendly, secure, intuitive)
   - Contradiction (two statements disagree)
   - Edge case (empty, maximum, concurrent, time zone, retry, partial failure)
   - Dependency (another system, team or data is needed)
   - Missing requirement (notification, audit, permission, accessibility, data retention)
4. **Draft acceptance criteria** as numbered `AC-1`, `AC-2`, and so on, in Given/When/Then.
   Cover the main path, each rule, and at least one negative case per rule.
   One behaviour per criterion.
5. **Tag each criterion** with a suggested test level (unit, API, UI) following the test
   pyramid: prefer the lowest level that can prove it. Add a priority (High, Medium, Low)
   based on user impact and risk.
6. **Report** in the format below. If the story is too unclear to refine, say so and stop
   after the questions.

## Output format

```
## Story review: <id and title>

### Verdict
READY | NEEDS ANSWERS | NOT READY  (one line why)

### INVEST check
<one line per failed letter, or "All pass">

### Questions for the product owner
| # | Type | Question | Why it matters |

### Acceptance criteria (draft)
| ID | Given / When / Then | Status | Level | Priority |

### Out of scope noted
<ideas you did not add to the criteria>
```

Verdict meaning: READY means no blocking question. NEEDS ANSWERS means criteria can be drafted
but some are `ASSUMPTION`. NOT READY means the goal itself is unclear.

## Adapting to a company

Add local conventions in the repository's `CLAUDE.md` or a `docs/conventions.md`: the team's
definition of ready, required fields, ticket format and risk categories. Read them first and
follow them where they differ from this skill.
