# My LeetCode Progress

Study log of LeetCode problems in Python. Each problem has one Markdown file with a short summary, my attempts, the working solution, complexity, notes, and review hints from coaching sessions with Claude (hints only, no handed-out answers unless noted).

**Legend:** ✅ solved · 🟡 unfinished or follow-up still open

## Problems

| # | Title | Difficulty | Topics | Status |
|---|---|---|---|---|
| 22 | [Generate Parentheses](problems/0022-generate-parentheses.md) | Medium | Backtracking | ✅ |
| 83 | [Remove Duplicates from Sorted List](problems/0083-remove-duplicates-from-sorted-list.md) | Easy | Linked List | 🟡 |
| 171 | [Excel Sheet Column Number](problems/0171-excel-sheet-column-number.md) | Easy | Math, String | ✅ |
| 190 | [Reverse Bits](problems/0190-reverse-bits.md) | Easy | Bit Manipulation | ✅ |
| 202 | [Happy Number](problems/0202-happy-number.md) | Easy | Hash Set, Floyd's Cycle | ✅ |
| 205 | [Isomorphic Strings](problems/0205-isomorphic-strings.md) | Easy | Hash Table | ✅ 🟡 |
| 219 | [Contains Duplicate II](problems/0219-contains-duplicate-ii.md) | Easy | Hash Table, Sliding Window | ✅ 🟡 |
| 258 | [Add Digits](problems/0258-add-digits.md) | Easy | Math | ✅ 🟡 |
| 326 | [Power of Three](problems/0326-power-of-three.md) | Easy | Math | ✅ |
| 344 | [Reverse String](problems/0344-reverse-string.md) | Easy | Two Pointers | ✅ |
| 367 | [Valid Perfect Square](problems/0367-valid-perfect-square.md) | Easy | Binary Search | ✅ |
| 383 | [Ransom Note](problems/0383-ransom-note.md) | Easy | Counting | ✅ |
| 387 | [First Unique Character in a String](problems/0387-first-unique-character-in-a-string.md) | Easy | Counting | ✅ |
| 389 | [Find the Difference](problems/0389-find-the-difference.md) | Easy | Bit Manipulation, Counting | ✅ 🟡 |
| 415 | [Add Strings](problems/0415-add-strings.md) | Easy | Simulation | ✅ 🟡 |
| 463 | [Island Perimeter](problems/0463-island-perimeter.md) | Easy | Matrix | 🟡 |
| 482 | [License Key Formatting](problems/0482-license-key-formatting.md) | Easy | String | ✅ 🟡 |
| 496 | [Next Greater Element I](problems/0496-next-greater-element-i.md) | Easy | Monotonic Stack | ✅ 🟡 |
| 678 | [Valid Parenthesis String](problems/0678-valid-parenthesis-string.md) | Medium | Stack, Greedy | ✅ 🟡 |
| 921 | [Minimum Add to Make Parentheses Valid](problems/0921-minimum-add-to-make-parentheses-valid.md) | Medium | Greedy | ✅ |
| 1021 | [Remove Outermost Parentheses](problems/1021-remove-outermost-parentheses.md) | Easy | Stack | ✅ |
| 1201 | [Ugly Number III](problems/1201-ugly-number-iii.md) | Medium | Binary Search, Math | 🟡 |
| 1352 | [Product of the Last K Numbers](problems/1352-product-of-the-last-k-numbers.md) | Medium | Design, Prefix Product | ✅ |
| 1385 | [Find the Distance Value Between Two Arrays](problems/1385-find-the-distance-value-between-two-arrays.md) | Easy | Binary Search | ✅ |
| 2333 | [Minimum Sum of Squared Difference](problems/2333-minimum-sum-of-squared-difference.md) | Medium | Greedy, Counting | 🟡 |
| 2409 | [Count Days Spent Together](problems/2409-count-days-spent-together.md) | Easy | Math, String | 🟡 |
| 2747 | [Count Zero Request Servers](problems/2747-count-zero-request-servers.md) | Medium | Sliding Window | 🟡 |
| 3105 | [Longest Strictly Increasing or Strictly Decreasing Subarray](problems/3105-longest-strictly-increasing-or-strictly-decreasing-subarray.md) | Easy | Array | ✅ 🟡 |
| 3364 | [Minimum Positive Sum Subarray](problems/3364-minimum-positive-sum-subarray.md) | Easy | Prefix Sum | ✅ 🟡 |
| 3411 | [Maximum Subarray With Equal Products](problems/3411-maximum-subarray-with-equal-products.md) | Easy | Math, Number Theory | 🟡 |
| 3693 | [Climbing Stairs II](problems/3693-climbing-stairs-ii.md) | Medium | Dynamic Programming | 🟡 |

## Patterns learned

| Pattern | Problems |
|---|---|
| Counter / balance for parentheses | 921, 1021, 678 |
| Stack of indices | 678 |
| Backtracking with pruning | 22 |
| Counting array / hash map | 383, 387, 389, 2333 |
| Two pointers | 344, 83 |
| Fast & slow pointers (Floyd) | 202 |
| Sliding window | 219, 2747 |
| Binary search (indices or answer values) | 367, 1385, 1201 |
| Prefix sums / products | 3364, 1352 |
| Monotonic stack | 496 |
| Dynamic programming | 3693 |
| Bit manipulation, XOR | 190, 389 |
| Math tricks (Horner, digital root, inclusion–exclusion) | 171, 258, 326, 1201 |

## Recurring mistakes to watch

- Statement order: using a value after resetting it (`k = 0` too early), reading a bit after shifting it away.
- Off-by-one: 1-indexed statements vs 0-indexed lists; inclusive vs exclusive slice ends.
- Loop variable confusion: iterating values when indices were meant (`for j in row`), comparing an index with a time.
- Typos that still run: `j-1` vs `j-i`, `** d` vs `** 2`.
- O(n) operations hidden in loops: `list.remove`, `x in list`, slicing.
- Tests that only cover the "best answer starts at index 0" case.

## Adding a new problem

Copy [`TEMPLATE.md`](TEMPLATE.md) to `problems/NNNN-title-slug.md`, fill it in, and add a row above.
