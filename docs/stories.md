# User stories

| id | title |
|----|-------|
| BOOK-1 | As a guest, I can book a room. |
| BOOK-2 | As a guest, I can check which rooms are available for my dates. |

## BOOK-1: acceptance criteria

Reviewed 2026-12-27. The review, the 15 questions and the product owner's first answers are in `docs/reports/story-review-BOOK-1.md`. This section is the live version.

Status `Clear` means stated by the product owner. `ASSUMPTION` stays open until the product owner answers or the probe stage records the real behaviour. Priority (High, Medium, Low) is a suggestion and is separate from suite (smoke or regression), which test design decides.

| ID | Status | Level | Priority | Criterion |
|----|--------|-------|----------|-----------|
| AC-1 | Clear | API + 1 UI journey | High | Given a room is free for the chosen dates, when the guest submits all required fields with valid values, then the booking is created and the guest sees an on-screen confirmation with the booked dates. |
| AC-2 | Clear | API | High | Given a booking was created, when it is read back, then it holds the submitted guest details, room and dates. (confirmed in round 2) |
| AC-3 | Clear | API | High | Given a required field (first name, last name, email, phone, room, check-in, check-out) is missing, when the guest submits, then the response is 400 naming the invalid field and no booking is created. |
| AC-4 | Clear | API | High | Given the email is not valid, or the phone contains non-digits, when the guest submits, then the response is 400 naming the invalid field and no booking is created. |
| AC-5 | Clear | API | High | Given check-out is not after check-in, when the guest submits, then the response is 400 naming the date field and no booking is created. |
| AC-6 | Clear | API | High | Given a stay of exactly 1 night and a stay of exactly 30 nights, when the guest submits, then each booking is created. |
| AC-7 | Clear | API | High | Given a stay of 31 nights, when the guest submits, then the response is 400 naming the date field and no booking is created. |
| AC-8 | Clear | API | Medium | Given check-in is today, when the guest submits, then the booking is created. Given check-in is yesterday, then the response is 400 and no booking is created. |
| AC-9 | Clear | API | High | Given a room is booked for a night in the requested range, when the guest submits an overlapping range, then the response is 409 and the existing booking is unchanged. |
| AC-10 | Clear | API | High | Given another guest's booking ends on day D (check-out), when the guest books the same room with check-in on day D, then the booking is created. |
| AC-11 | Clear | API | Medium | Given the room id does not exist, when the guest submits, then the response is 404 and no booking is created. |
| AC-12 | Clear | API | Medium | Given a booking is rejected (400, 404 or 409), when the room is checked, then no partial booking is stored. (confirmed in round 2) |
| AC-13 | Clear | API | Medium | Given a successful booking, when the room is checked for availability for those dates (BOOK-2), then it shows as unavailable. |
| AC-14 | Clear | API | Medium | Given the same valid request is submitted twice, when both complete, then the first succeeds, the second returns 409, and exactly one booking exists. |
| AC-15 | Clear | API | Medium | Given two guests submit the same room and dates at the same time, when both complete, then exactly one succeeds and the other gets 409. |
| AC-16 | Clear | API | Low | Given no login or token, when the guest submits a valid booking, then the booking is created. |
| AC-17 | Clear | UI | Medium | Given the guest picks a room from the availability list, when the summary is shown, then it displays the price. |
| AC-18 | Clear | API | Low | Given check-in is 365 days ahead (today + 365), when the guest submits, then the booking is created. |
| AC-19 | Clear | API | Low | Given check-in is more than 365 days ahead, when the guest submits, then the response is 400 naming the date field. (answered in round 2) |
| AC-20 | ASSUMPTION | API | Medium | Given a first name, last name or phone at, or one beyond, the service's length limit, when the guest submits, then the service behaves as the limit says. The limits are not defined by the product owner: the probe stage records the real limits and any mismatch goes back to the product owner. |
| AC-21 | Clear | UI | Low | Given the price on the summary, when the guest confirms, then the total equals the room price per night times the number of nights. (answered in round 2) |

### Scope

In: create a booking as a guest, by the UI (room picked from the BOOK-2 list) or directly by room id; price shown on the summary; on-screen confirmation with the dates.

Out, as separate stories: change or cancel a booking, payment, tax or deposit, email, accounts, non-functional targets, admin view and reports.

### Round 2 decisions (2026-12-27)

- Check-in more than 365 days ahead: rejected with 400 naming the date field (AC-19).
- Price: room price per night times the number of nights (AC-21).
- A created booking reads back with the submitted data (AC-2). A rejected request stores nothing (AC-12).
- AC-20 stays open until the probe stage records the real length limits.

## BOOK-2: acceptance criteria

Not yet reviewed.
