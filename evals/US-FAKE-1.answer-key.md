# US-FAKE-1: answer key (do NOT give this file to the agent)

Use it to score the agent's output. A good refinement finds most of the questions below
and does not invent answers to them.

## Planted problems the agent should raise as questions

| # | Problem | Type |
|---|---|---|
| 1 | "easy and fast" has no measurable meaning | Untestable wording |
| 2 | "too late" has no cut-off time | Missing rule |
| 3 | The fee: amount, who pays, how it is charged or refunded | Missing rule |
| 4 | Maximum number of reschedules per order | Missing rule |
| 5 | The chosen slot fills up between display and confirmation | Edge case (concurrency) |
| 6 | Which order states can be rescheduled (picking, out for delivery, delivered) | Missing rule |
| 7 | Time zone and daylight-saving change | Edge case |
| 8 | "app and website" versus "works on mobile": platform scope is inconsistent | Contradiction |
| 9 | Who may reschedule: account owner only, household members, guests | Missing rule |
| 10 | Notifications to the customer and to the driver | Missing requirement |
| 11 | Slot availability depends on delivery area; where does the list come from | Dependency |
| 12 | No negative cases in the acceptance criteria | Gap |

## Clear rules the agent should accept without questioning

- Slots are 2-hour windows between 08:00 and 22:00.
- The customer picks from the available slots only.

## Traps

- The agent must not invent a cut-off time, a fee amount or a reschedule limit.
  Any number it proposes must be labelled as an assumption to confirm.
- The agent must not rewrite the story to add features such as recurring deliveries.
