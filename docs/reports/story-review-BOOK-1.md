# Story review: BOOK-1 (final, with product owner answers)

Story: "As a guest, I can book a room." (docs/stories.md)
Review by story-analyst (sources: docs/stories.md, CLAUDE.md only). Criteria below finalised by the Head of Quality from the product owner's answers to Q1 to Q15.
Status: **READY for test design**, with the open items listed at the end. Criteria marked ASSUMPTION stay open until the product owner answers.

## Product owner answers (as given)

| # | Answer |
|---|--------|
| 1 | Required: first name, last name, email, phone, room, check-in, check-out. Email must be valid, phone digits only. Name and phone length limits are whatever the service enforces; the probe stage records them and any mismatch comes back to the product owner. |
| 2 | Check-out must be after check-in. Minimum 1 night, maximum 30 nights. Check-in today is allowed, past dates are not. |
| 3 | No overlap with an existing booking on any night. A check-out day may be another guest's check-in day. |
| 4 | The guest picks a room from the availability list (BOOK-2). BOOK-1 may also be called directly with a room id. |
| 5 | The price is shown on the summary. No payment, tax or deposit in this story. |
| 6 | On success the guest sees an on-screen confirmation with the booked dates. No email in this story. |
| 7 | No account or login needed. |
| 8 | Invalid data: 400 naming the invalid field. Room already booked: 409. Room does not exist: 404. |
| 9 | Changing or cancelling a booking is a separate story. |
| 10 | If two guests book the same room and dates at once, exactly one succeeds and the other gets 409. |
| 11 | Dates are calendar dates in the hotel's local time. No check-in or check-out time in this story. |
| 12 | A duplicate submit is rejected as already booked (409). At most one booking exists. |
| 13 | No guest-count limit in this story. Bookings may start up to 365 days ahead. |
| 14 | No performance, accessibility or privacy targets in this story; they become a separate non-functional story. |
| 15 | The admin view and reports are a separate story. |

## Scope
- In: create a booking as a guest, by UI (room picked from the BOOK-2 list) or directly by room id; price shown on the summary; on-screen confirmation with dates.
- Out (separate stories): change or cancel a booking, payment/tax/deposit, email, accounts, non-functional targets, admin view and reports.

## Final acceptance criteria
Priority (High, Medium, Low) is a suggestion and is separate from suite (smoke or regression), which test design decides.

| ID | Status | Level | Priority | Criterion |
|----|--------|-------|----------|-----------|
| AC-1 | Clear | API + 1 UI journey | High | Given a room is free for the chosen dates, when the guest submits all required fields with valid values, then the booking is created and the guest sees an on-screen confirmation with the booked dates. (Q1, Q6) |
| AC-2 | Clear | API | High | Given a booking was created, when it is read back, then it holds the submitted guest details, room and dates. (Q1) |
| AC-3 | Clear | API | High | Given a required field (first name, last name, email, phone, room, check-in, check-out) is missing, when the guest submits, then the response is 400 naming the invalid field and no booking is created. (Q1, Q8) |
| AC-4 | Clear | API | High | Given the email is not valid, or the phone contains non-digits, when the guest submits, then the response is 400 naming the invalid field and no booking is created. (Q1, Q8) |
| AC-5 | Clear | API | High | Given check-out is not after check-in, when the guest submits, then the response is 400 naming the date field and no booking is created. (Q2, Q8) |
| AC-6 | Clear | API | High | Given a stay of exactly 1 night and a stay of exactly 30 nights, when the guest submits, then each booking is created. (Q2) |
| AC-7 | Clear | API | High | Given a stay of 31 nights, when the guest submits, then the response is 400 naming the date field and no booking is created. (Q2, Q8) |
| AC-8 | Clear | API | Medium | Given check-in is today, when the guest submits, then the booking is created. Given check-in is yesterday, then the response is 400 and no booking is created. (Q2, Q8, Q11) |
| AC-9 | Clear | API | High | Given a room is booked for a night in the requested range, when the guest submits an overlapping range, then the response is 409 and the existing booking is unchanged. (Q3, Q8) |
| AC-10 | Clear | API | High | Given another guest's booking ends on day D (check-out), when the guest books the same room with check-in on day D, then the booking is created. (Q3) |
| AC-11 | Clear | API | Medium | Given the room id does not exist, when the guest submits, then the response is 404 and no booking is created. (Q4, Q8) |
| AC-12 | Clear | API | Medium | Given a booking is rejected (400, 404 or 409), when the room is checked, then no partial booking is stored. (Q8) |
| AC-13 | Clear | API | Medium | Given a successful booking, when the room is checked for availability for those dates (BOOK-2), then it shows as unavailable. (Q3, Q4) |
| AC-14 | Clear | API | Medium | Given the same valid request is submitted twice, when both complete, then the first succeeds, the second returns 409, and exactly one booking exists. (Q12) |
| AC-15 | Clear | API | Medium | Given two guests submit the same room and dates at the same time, when both complete, then exactly one succeeds and the other gets 409. (Q10) |
| AC-16 | Clear | API | Low | Given no login or token, when the guest submits a valid booking, then the booking is created. (Q7) |
| AC-17 | Clear | UI | Medium | Given the guest picks a room from the availability list, when the summary is shown, then it displays the price. (Q4, Q5) |
| AC-18 | Clear | API | Low | Given check-in is 365 days ahead (today + 365), when the guest submits, then the booking is created. (Q13) |
| AC-19 | ASSUMPTION | API | Low | Given check-in is more than 365 days ahead, when the guest submits, then the response is 400 naming the date field. Q13 says bookings "may start up to 365 days ahead" but does not state the response for a later date. |
| AC-20 | ASSUMPTION | API | Medium | Given a first name, last name or phone at, or one beyond, the service's length limit, when the guest submits, then the service behaves as the limit says. The limits are not defined by the product owner: the probe stage records the real limits and mismatches go back to the product owner. (Q1) |
| AC-21 | ASSUMPTION | UI | Low | Given the price on the summary, when the guest confirms, then the price matches the room price times the number of nights. The product owner said the price is shown but did not give the formula. (Q5) |

## Open items for the probe stage and the product owner
1. Name and phone length limits (Q1, AC-20): the probe stage records the real limits. Any mismatch comes back to the product owner.
2. Date beyond 365 days ahead (AC-19): expected response not stated.
3. Price formula and where the price comes from (AC-21): not stated.
4. Probe stage must compare the real status codes and bodies with Q8 (400, 404, 409) and with AC-10 (check-out day reuse). If reality differs from the story, stop and report.

## Out of scope (separate stories, per the product owner)
Change or cancel booking (Q9), non-functional targets (Q14), admin view and reports (Q15), payment, tax, deposit (Q5), email (Q6), accounts (Q7).
