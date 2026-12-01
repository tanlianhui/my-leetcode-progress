# 2409. Count Days Spent Together

**Difficulty:** Easy · **Topics:** Math, String · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/count-days-spent-together/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| Python3 | 0 ms | 100.0% | 19.2 MB | 48.3% | 2026-10-26 | 2 |
<!-- stats:end -->

## Summary
Two people are in a city between `"MM-DD"` dates (inclusive). Count the days they overlap, in a non-leap year.

## Attempt 1
```python
class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        alice_arrive_day = sum(days[:int(arriveAlice[0:2])+1]) + int(arriveAlice[3:])
        alice_leave_day = sum(days[:int(leaveAlice[0:2])+1]) + int(leaveAlice[3:])
        bob_arrive_day = sum(days[:int(arriveBob[0:2])+1]) + int(arriveBob[3:])
        bob_leave_day = sum(days[:int(leaveBob[0:2])+1]) + int(leaveBob[3:])
        print(alice_arrive_day, alice_leave_day, bob_arrive_day, bob_leave_day)

        if bob_arrive_day <= alice_arrive_day:  # Alice arrives later
            if alice_arrive_day <= bob_leave_day:
                return min(alice_leave_day, bob_leave_day) - alice_arrive_day + 1
            else:
                return 0
        else:  # Bob arrives later
            if bob_arrive_day <= alice_leave_day:
                return min(alice_leave_day, bob_leave_day) - bob_arrive_day + 1
            else:
                return 0
```
Case `"03-05" "07-14" "04-14" "09-21"` returns 93, expected 92.

Bug: `days[:month+1]` also counted the current month and the next one (`"01-01"` became day 60). Offsets differ by month, so they only cancelled when all dates shared a month.

## Final solution
```python
class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        alice_arrive_day = sum(days[:int(arriveAlice[0:2])-1]) + int(arriveAlice[3:])
        alice_leave_day = sum(days[:int(leaveAlice[0:2])-1]) + int(leaveAlice[3:])
        bob_arrive_day = sum(days[:int(arriveBob[0:2])-1]) + int(arriveBob[3:])
        bob_leave_day = sum(days[:int(leaveBob[0:2])-1]) + int(leaveBob[3:])

        if bob_arrive_day <= alice_arrive_day: # Alice arrives later
            if alice_arrive_day <= bob_leave_day:
                return min(alice_leave_day, bob_leave_day) - alice_arrive_day + 1
            else:
                return 0
        else: # Bob arrives later
            if bob_arrive_day <= alice_leave_day:
                return min(alice_leave_day, bob_leave_day) - bob_arrive_day + 1
            else:
                return 0
```
Check: Apr 14 = day 104, Jul 14 = day 195, so 195 − 104 + 1 = 92.

## Improvements to try (optional)
- A helper `to_day(s)` instead of writing the conversion four times.
- Overlap in one line: starts at the **later** arrival, ends at the **earlier** departure. Which built-ins give those? What if the result is negative?

## Notes
- Mixed 0-indexed lists and 1-indexed months are a classic off-by-one source.
- A test that passes because every date is in the same month hides this kind of bug.
