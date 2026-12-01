# 1280. Students and Examinations

**Difficulty:** Easy · **Topics:** Database · **Status:** ✅ Solved
**Link:** https://leetcode.com/problems/students-and-examinations/

<!-- stats:start -->
## LeetCode stats (latest accepted submission)
| Language | Runtime | Beats | Memory | Beats | Accepted on | Total submissions |
|---|---|---|---|---|---|---|
| MySQL | 992 ms | 76.7% | 0B | 100.0% | 2025-10-17 | 2 |
<!-- stats:end -->

## Summary
Exam count for every student × subject pair, including zero.

## Accepted solution
```sql
# Write your MySQL query statement below
select 
    st.student_id, 
    st.student_name, 
    su.subject_name, 
    count(ex.subject_name) as attended_exams
from Students st
join Subjects su
left join Examinations ex
on st.student_id = ex.student_id
and su.subject_name = ex.subject_name
group by st.student_id, su.subject_name
order by student_id ASC, su.subject_name ASC
```

## Complexity
Query: cross join students and subjects, `LEFT JOIN` exams, `COUNT` per pair.

## Notes
_To add._
