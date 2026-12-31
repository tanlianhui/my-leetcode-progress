# My LeetCode Progress

Study log of LeetCode problems, mostly in Python (plus MySQL and Pandas). Each problem has one Markdown file with my accepted code, LeetCode runtime/memory stats, and, where I've written them, a summary, attempts, complexity, notes, and review hints from coaching sessions with Claude (hints only, no handed-out answers unless noted).

**Solved:** 245 (167 Easy · 71 Medium · 7 Hard) · stats as of 2026-12-01

For problems imported from LeetCode, the summary and complexity lines were drafted by Claude from my accepted code (complexity describes my code, not the optimal solution). Notes are mine to add.

**Legend:** ✅ solved · 🟡 unfinished or follow-up still open · "beats" = LeetCode percentile of my latest accepted submission

To refresh stats and add new problems: run [`tools/export_snippet.js`](tools/export_snippet.js) in the browser console on leetcode.com, move the downloaded file to `data/`, then `python tools/build_from_export.py`.

## Problems

<!-- index:start -->
| # | Title | Difficulty | Topics | Runtime beats | Memory beats | Status |
|---|---|---|---|---|---|---|
| 1 | [Two Sum](problems/0001-two-sum.md) | Easy | Array, Hash Table | 100.0% | 57.9% | ✅ |
| 2 | [Add Two Numbers](problems/0002-add-two-numbers.md) | Medium | Linked List, Math, Recursion | 5.7% | 100.0% | ✅ |
| 3 | [Longest Substring Without Repeating Characters](problems/0003-longest-substring-without-repeating-characters.md) | Medium | Hash Table, String, Sliding Window | 100.0% | 100.0% | ✅ |
| 4 | [Median of Two Sorted Arrays](problems/0004-median-of-two-sorted-arrays.md) | Hard | Array, Binary Search, Divide and Conquer | 100.0% | 50.3% | ✅ |
| 5 | [Longest Palindromic Substring](problems/0005-longest-palindromic-substring.md) | Medium | Two Pointers, String, Dynamic Programming | 30.7% | 22.9% | ✅ |
| 6 | [Zigzag Conversion](problems/0006-zigzag-conversion.md) | Medium | String | 51.3% | 28.2% | ✅ |
| 7 | [Reverse Integer](problems/0007-reverse-integer.md) | Medium | Math | 0.8% | 88.3% | ✅ |
| 9 | [Palindrome Number](problems/0009-palindrome-number.md) | Easy | Math | 5.0% | 100.0% | ✅ |
| 12 | [Integer to Roman](problems/0012-integer-to-roman.md) | Medium | Hash Table, Math, String | 55.6% | 41.0% | ✅ |
| 13 | [Roman to Integer](problems/0013-roman-to-integer.md) | Easy | Hash Table, Math, String | 6.5% | 100.0% | ✅ |
| 14 | [Longest Common Prefix](problems/0014-longest-common-prefix.md) | Easy | Array, String, Trie | 2.6% | 100.0% | ✅ |
| 16 | [3Sum Closest](problems/0016-3sum-closest.md) | Medium | Array, Two Pointers, Sorting | 69.1% | 22.4% | ✅ |
| 20 | [Valid Parentheses](problems/0020-valid-parentheses.md) | Easy | String, Stack, Bracket Sequences | 3.3% | 100.0% | ✅ |
| 21 | [Merge Two Sorted Lists](problems/0021-merge-two-sorted-lists.md) | Easy | Linked List, Recursion | 8.6% | 43.7% | ✅ |
| 22 | [Generate Parentheses](problems/0022-generate-parentheses.md) | Medium | Backtracking, String | 100.0% | 64.8% | ✅ |
| 26 | [Remove Duplicates from Sorted Array](problems/0026-remove-duplicates-from-sorted-array.md) | Easy | Array, Two Pointers | 5.4% | 100.0% | ✅ |
| 27 | [Remove Element](problems/0027-remove-element.md) | Easy | Array, Two Pointers | 0.1% | 100.0% | ✅ |
| 28 | [Find the Index of the First Occurrence in a String](problems/0028-find-the-index-of-the-first-occurrence-in-a-string.md) | Easy | Two Pointers, String, String Matching | 5.0% | 100.0% | ✅ |
| 35 | [Search Insert Position](problems/0035-search-insert-position.md) | Easy | Array, Binary Search | 0.3% | 100.0% | ✅ |
| 48 | [Rotate Image](problems/0048-rotate-image.md) | Medium | Array, Math, Matrix | 100.0% | 70.6% | ✅ |
| 58 | [Length of Last Word](problems/0058-length-of-last-word.md) | Easy | String | 0.3% | 100.0% | ✅ |
| 61 | [Rotate List](problems/0061-rotate-list.md) | Medium | Linked List, Two Pointers | 27.4% | 19.1% | ✅ |
| 66 | [Plus One](problems/0066-plus-one.md) | Easy | Array, Math | 0.0% | 100.0% | ✅ |
| 67 | [Add Binary](problems/0067-add-binary.md) | Easy | Math, String, Bit Manipulation | 4.0% | 100.0% | ✅ |
| 69 | [Sqrt(x)](problems/0069-sqrtx.md) | Easy | Math, Binary Search, Newton's Method | 22.3% | 100.0% | ✅ |
| 70 | [Climbing Stairs](problems/0070-climbing-stairs.md) | Easy | Math, Dynamic Programming, Memoization | 0.1% | 100.0% | ✅ |
| 83 | [Remove Duplicates from Sorted List](problems/0083-remove-duplicates-from-sorted-list.md) | Easy | Linked List | 100.0% | 13.7% | ✅ |
| 88 | [Merge Sorted Array](problems/0088-merge-sorted-array.md) | Easy | Array, Two Pointers, Sorting | 1.7% | 100.0% | ✅ |
| 100 | [Same Tree](problems/0100-same-tree.md) | Easy | Tree, Depth-First Search, Breadth-First Search | 100.0% | 42.8% | ✅ |
| 115 | [Distinct Subsequences](problems/0115-distinct-subsequences.md) | Hard | String, Dynamic Programming | 60.4% | 36.0% | ✅ |
| 118 | [Pascal's Triangle](problems/0118-pascals-triangle.md) | Easy | Array, Dynamic Programming | 100.0% | 70.8% | ✅ |
| 119 | [Pascal's Triangle II](problems/0119-pascals-triangle-ii.md) | Easy | Array, Dynamic Programming | 100.0% | 36.4% | ✅ |
| 121 | [Best Time to Buy and Sell Stock](problems/0121-best-time-to-buy-and-sell-stock.md) | Easy | Array, Dynamic Programming | 50.4% | 89.4% | ✅ |
| 125 | [Valid Palindrome](problems/0125-valid-palindrome.md) | Easy | Two Pointers, String | 93.8% | 39.1% | ✅ |
| 136 | [Single Number](problems/0136-single-number.md) | Easy | Array, Bit Manipulation | 10.1% | 47.0% | ✅ |
| 168 | [Excel Sheet Column Title](problems/0168-excel-sheet-column-title.md) | Easy | Math, String | 100.0% | 90.1% | ✅ |
| 169 | [Majority Element](problems/0169-majority-element.md) | Easy | Array, Hash Table, Divide and Conquer | 95.4% | 17.5% | ✅ |
| 171 | [Excel Sheet Column Number](problems/0171-excel-sheet-column-number.md) | Easy | Math, String | 100.0% | 26.8% | ✅ |
| 190 | [Reverse Bits](problems/0190-reverse-bits.md) | Easy | Bit Manipulation | 100.0% | 86.1% | ✅ |
| 191 | [Number of 1 Bits](problems/0191-number-of-1-bits.md) | Easy | Divide and Conquer, Bit Manipulation | 100.0% | 11.9% | ✅ |
| 197 | [Rising Temperature](problems/0197-rising-temperature.md) | Easy | Database | 71.9% | 100.0% | ✅ |
| 202 | [Happy Number](problems/0202-happy-number.md) | Easy | Hash Set, Math, Two Pointers | 100.0% | 38.7% | ✅ |
| 205 | [Isomorphic Strings](problems/0205-isomorphic-strings.md) | Easy | Hash Table, String | 96.3% | 76.8% | ✅ |
| 217 | [Contains Duplicate](problems/0217-contains-duplicate.md) | Easy | Array, Hash Table, Sorting | 91.9% | 36.1% | ✅ |
| 219 | [Contains Duplicate II](problems/0219-contains-duplicate-ii.md) | Easy | Hash Table, Sliding Window | 66.6% | 60.0% | ✅ 🟡 |
| 228 | [Summary Ranges](problems/0228-summary-ranges.md) | Easy | Array | 100.0% | 38.6% | ✅ |
| 231 | [Power of Two](problems/0231-power-of-two.md) | Easy | Math, Bit Manipulation, Recursion | 100.0% | 64.1% | ✅ |
| 242 | [Valid Anagram](problems/0242-valid-anagram.md) | Easy | Hash Table, String, Sorting | 80.6% | 97.4% | ✅ |
| 258 | [Add Digits](problems/0258-add-digits.md) | Easy | Math | 100.0% | 86.8% | ✅ |
| 263 | [Ugly Number](problems/0263-ugly-number.md) | Easy | Math | 100.0% | 17.2% | ✅ |
| 268 | [Missing Number](problems/0268-missing-number.md) | Easy | Array, Hash Table, Math | 100.0% | 64.4% | ✅ |
| 290 | [Word Pattern](problems/0290-word-pattern.md) | Easy | Hash Table, String | 100.0% | 39.8% | ✅ |
| 292 | [Nim Game](problems/0292-nim-game.md) | Easy | Math, Brainteaser, Minimax | 100.0% | 57.2% | ✅ |
| 319 | [Bulb Switcher](problems/0319-bulb-switcher.md) | Medium | Math, Brainteaser | 100.0% | 28.87% | ✅ |
| 326 | [Power of Three](problems/0326-power-of-three.md) | Easy | Math | 55.6% | 15.3% | ✅ |
| 338 | [Counting Bits](problems/0338-counting-bits.md) | Easy | Dynamic Programming, Bit Manipulation | 98.4% | 44.5% | ✅ |
| 342 | [Power of Four](problems/0342-power-of-four.md) | Easy | Math, Bit Manipulation, Recursion | 100.0% | 13.6% | ✅ |
| 344 | [Reverse String](problems/0344-reverse-string.md) | Easy | Two Pointers, String | 10.6% | 44.3% | ✅ |
| 349 | [Intersection of Two Arrays](problems/0349-intersection-of-two-arrays.md) | Easy | Array, Hash Table, Two Pointers | 100.0% | 78.2% | ✅ |
| 367 | [Valid Perfect Square](problems/0367-valid-perfect-square.md) | Easy | Binary Search, Math | 25.3% | 7.7% | ✅ |
| 383 | [Ransom Note](problems/0383-ransom-note.md) | Easy | Hash Table, Counting | 86.8% | 26.8% | ✅ |
| 387 | [First Unique Character in a String](problems/0387-first-unique-character-in-a-string.md) | Easy | Hash Table, String, Counting | 100.0% | 60.8% | ✅ |
| 389 | [Find the Difference](problems/0389-find-the-difference.md) | Easy | Hash Table, Bit Manipulation, Sorting | 71.4% | 37.0% | ✅ |
| 392 | [Is Subsequence](problems/0392-is-subsequence.md) | Easy | Two Pointers, String, Dynamic Programming | 100.0% | 39.5% | ✅ |
| 412 | [Fizz Buzz](problems/0412-fizz-buzz.md) | Easy | Math, String, Simulation | 41.5% | 16.3% | ✅ |
| 414 | [Third Maximum Number](problems/0414-third-maximum-number.md) | Easy | Array, Sorting | 58.4% | 24.0% | ✅ |
| 415 | [Add Strings](problems/0415-add-strings.md) | Easy | Math, String, Simulation | 78.7% | 20.8% | ✅ |
| 453 | [Minimum Moves to Equal Array Elements](problems/0453-minimum-moves-to-equal-array-elements.md) | Medium | Array, Math | 98.0% | 72.5% | ✅ |
| 459 | [Repeated Substring Pattern](problems/0459-repeated-substring-pattern.md) | Easy | String, String Matching, Z Algorithm | 61.4% | 43.5% | ✅ |
| 462 | [Minimum Moves to Equal Array Elements II](problems/0462-minimum-moves-to-equal-array-elements-ii.md) | Medium | Array, Math, Sorting | 25.5% | 97.5% | ✅ |
| 463 | [Island Perimeter](problems/0463-island-perimeter.md) | Easy | Array, Matrix | 83.1% | 73.0% | ✅ |
| 482 | [License Key Formatting](problems/0482-license-key-formatting.md) | Easy | String | 95.6% | 59.3% | ✅ |
| 486 | [Predict the Winner](problems/0486-predict-the-winner.md) | Medium | Array, Math, Dynamic Programming | 100.0% | 78.9% | ✅ |
| 496 | [Next Greater Element I](problems/0496-next-greater-element-i.md) | Easy | Monotonic Stack, Hash Table | 12.7% | 73.0% | ✅ 🟡 |
| 504 | [Base 7](problems/0504-base-7.md) | Easy | Math, String | 100.0% | 44.2% | ✅ |
| 509 | [Fibonacci Number](problems/0509-fibonacci-number.md) | Easy | Math, Dynamic Programming, Recursion | 63.8% | 27.3% | ✅ |
| 520 | [Detect Capital](problems/0520-detect-capital.md) | Easy | String | 100.0% | 14.5% | ✅ |
| 541 | [Reverse String II](problems/0541-reverse-string-ii.md) | Easy | Two Pointers, String | 100.0% | 26.8% | ✅ |
| 561 | [Array Partition](problems/0561-array-partition.md) | Easy | Array, Greedy, Sorting | 65.7% | 87.5% | ✅ |
| 570 | [Managers with at Least 5 Direct Reports](problems/0570-managers-with-at-least-5-direct-reports.md) | Medium | Database | 91.1% | 100.0% | ✅ |
| 572 | [Subtree of Another Tree](problems/0572-subtree-of-another-tree.md) | Easy | Tree, Depth-First Search, String Matching | 85.6% | 39.6% | ✅ |
| 577 | [Employee Bonus](problems/0577-employee-bonus.md) | Easy | Database | 70.0% | 100.0% | ✅ |
| 584 | [Find Customer Referee](problems/0584-find-customer-referee.md) | Easy | Database | 82.2% | 100.0% | ✅ |
| 595 | [Big Countries](problems/0595-big-countries.md) | Easy | Database | 64.5% | 100.0% | ✅ |
| 620 | [Not Boring Movies](problems/0620-not-boring-movies.md) | Easy | Database | 99.8% | 100.0% | ✅ |
| 628 | [Maximum Product of Three Numbers](problems/0628-maximum-product-of-three-numbers.md) | Easy | Array, Math, Sorting | 76.3% | 88.6% | ✅ |
| 657 | [Robot Return to Origin](problems/0657-robot-return-to-origin.md) | Easy | String, Simulation | 100.0% | 62.2% | ✅ |
| 672 | [Bulb Switcher II](problems/0672-bulb-switcher-ii.md) | Medium | Math, Bit Manipulation, Depth-First Search, Breadth-First Search | 100.0% | 34.25% | ✅ |
| 678 | [Valid Parenthesis String](problems/0678-valid-parenthesis-string.md) | Medium | Stack, Greedy, String | 100.0% | 58.1% | ✅ 🟡 |
| 746 | [Min Cost Climbing Stairs](problems/0746-min-cost-climbing-stairs.md) | Easy | Array, Dynamic Programming | 70.9% | 78.7% | ✅ |
| 796 | [Rotate String](problems/0796-rotate-string.md) | Easy | String, String Matching | 100.0% | 31.2% | ✅ |
| 835 | [Image Overlap](problems/0835-image-overlap.md) | Medium | Array, Matrix | 83.0% | 39.5% | ✅ |
| 836 | [Rectangle Overlap](problems/0836-rectangle-overlap.md) | Easy | Math, Geometry | 100.0% | 41.0% | ✅ |
| 877 | [Stone Game](problems/0877-stone-game.md) | Medium | Array, Math, Dynamic Programming | 100.0% | 58.3% | ✅ |
| 921 | [Minimum Add to Make Parentheses Valid](problems/0921-minimum-add-to-make-parentheses-valid.md) | Medium | Greedy, String | 100.0% | 83.4% | ✅ |
| 1021 | [Remove Outermost Parentheses](problems/1021-remove-outermost-parentheses.md) | Easy | Stack, String | 82.1% | 97.8% | ✅ |
| 1068 | [Product Sales Analysis I](problems/1068-product-sales-analysis-i.md) | Easy | Database | 18.6% | 100.0% | ✅ |
| 1075 | [Project Employees I](problems/1075-project-employees-i.md) | Easy | Database | 93.2% | 100.0% | ✅ |
| 1137 | [N-th Tribonacci Number](problems/1137-n-th-tribonacci-number.md) | Easy | Math, Dynamic Programming, Memoization | 100.0% | 86.8% | ✅ |
| 1148 | [Article Views I](problems/1148-article-views-i.md) | Easy | Database | 80.2% | 100.0% | ✅ |
| 1189 | [Maximum Number of Balloons](problems/1189-maximum-number-of-balloons.md) | Easy | Hash Table, String, Counting | 41.0% | 17.8% | ✅ |
| 1201 | [Ugly Number III](problems/1201-ugly-number-iii.md) | Medium | Binary Search, Math, Inclusion–Exclusion | — | — | 🟡 |
| 1211 | [Queries Quality and Percentage](problems/1211-queries-quality-and-percentage.md) | Easy | Database | 72.8% | 100.0% | ✅ |
| 1251 | [Average Selling Price](problems/1251-average-selling-price.md) | Easy | Database | 71.2% | 100.0% | ✅ |
| 1260 | [Shift 2D Grid](problems/1260-shift-2d-grid.md) | Easy | Array, Matrix, Simulation | 100.0% | 25.2% | ✅ |
| 1280 | [Students and Examinations](problems/1280-students-and-examinations.md) | Easy | Database | 76.7% | 100.0% | ✅ |
| 1288 | [Remove Covered Intervals](problems/1288-remove-covered-intervals.md) | Medium | Array, Sorting | 5.2% | 7.0% | ✅ |
| 1291 | [Sequential Digits](problems/1291-sequential-digits.md) | Medium | Enumeration | 100.0% | 14.3% | ✅ |
| 1331 | [Rank Transform of an Array](problems/1331-rank-transform-of-an-array.md) | Easy | Array, Hash Table, Sorting | 98.8% | 30.7% | ✅ |
| 1344 | [Angle Between Hands of a Clock](problems/1344-angle-between-hands-of-a-clock.md) | Medium | Math | 100.0% | 79.0% | ✅ |
| 1352 | [Product of the Last K Numbers](problems/1352-product-of-the-last-k-numbers.md) | Medium | Design, Prefix Product | 39.0% | 99.9% | ✅ |
| 1357 | [Apply Discount Every n Orders](problems/1357-apply-discount-every-n-orders.md) | Medium | Array, Hash Table, Design | 85.5% | 25.4% | ✅ |
| 1378 | [Replace Employee ID With The Unique Identifier](problems/1378-replace-employee-id-with-the-unique-identifier.md) | Easy | Database | 72.9% | 100.0% | ✅ |
| 1385 | [Find the Distance Value Between Two Arrays](problems/1385-find-the-distance-value-between-two-arrays.md) | Easy | Array, Binary Search, Sorting | 60.3% | 90.7% | ✅ |
| 1386 | [Cinema Seat Allocation](problems/1386-cinema-seat-allocation.md) | Medium | Array, Hash Table, Greedy | 38.0% | 8.0% | ✅ |
| 1464 | [Maximum Product of Two Elements in an Array](problems/1464-maximum-product-of-two-elements-in-an-array.md) | Easy | Array, Sorting, Heap (Priority Queue) | 100.0% | 6.3% | ✅ |
| 1510 | [Stone Game IV](problems/1510-stone-game-iv.md) | Hard | Math, Dynamic Programming, Minimax | 100.0% | 33.9% | ✅ |
| 1581 | [Customer Who Visited but Did Not Make Any Transactions](problems/1581-customer-who-visited-but-did-not-make-any-transactions.md) | Easy | Database | 94.9% | 100.0% | ✅ |
| 1614 | [Maximum Nesting Depth of the Parentheses](problems/1614-maximum-nesting-depth-of-the-parentheses.md) | Easy | String, Stack, Bracket Sequences | 100.0% | 66.7% | ✅ |
| 1633 | [Percentage of Users Attended a Contest](problems/1633-percentage-of-users-attended-a-contest.md) | Easy | Database | 84.7% | 100.0% | ✅ |
| 1661 | [Average Time of Process per Machine](problems/1661-average-time-of-process-per-machine.md) | Easy | Database | 75.9% | 100.0% | ✅ |
| 1674 | [Minimum Moves to Make Array Complementary](problems/1674-minimum-moves-to-make-array-complementary.md) | Medium | Array, Hash Table, Prefix Sum | 19.5% | 6.4% | ✅ |
| 1683 | [Invalid Tweets](problems/1683-invalid-tweets.md) | Easy | Database | 92.7% | 100.0% | ✅ |
| 1732 | [Find the Highest Altitude](problems/1732-find-the-highest-altitude.md) | Easy | Array, Prefix Sum | 100.0% | 6.7% | ✅ |
| 1752 | [Check if Array Is Sorted and Rotated](problems/1752-check-if-array-is-sorted-and-rotated.md) | Easy | Array | 100.0% | 8.2% | ✅ |
| 1757 | [Recyclable and Low Fat Products](problems/1757-recyclable-and-low-fat-products.md) | Easy | Database | 90.7% | 100.0% | ✅ |
| 1791 | [Find Center of Star Graph](problems/1791-find-center-of-star-graph.md) | Easy | Graph Theory | 100.0% | 37.68% | ✅ |
| 1833 | [Maximum Ice Cream Bars](problems/1833-maximum-ice-cream-bars.md) | Medium | Array, Greedy, Sorting | 75.6% | 40.1% | ✅ |
| 1844 | [Replace All Digits with Characters](problems/1844-replace-all-digits-with-characters.md) | Easy | String | 100.0% | 61.95% | ✅ |
| 1848 | [Minimum Distance to the Target Element](problems/1848-minimum-distance-to-the-target-element.md) | Easy | Array | 100.0% | 53.4% | ✅ |
| 1886 | [Determine Whether Matrix Can Be Obtained By Rotation](problems/1886-determine-whether-matrix-can-be-obtained-by-rotation.md) | Easy | Array, Matrix | 1.6% | 14.2% | ✅ |
| 1927 | [Sum Game](problems/1927-sum-game.md) | Medium | Math, String, Greedy | 96.1% | 6.8% | ✅ |
| 1961 | [Check If String Is a Prefix of Array](problems/1961-check-if-string-is-a-prefix-of-array.md) | Easy | Array, Two Pointers, String | 100.0% | 28.62% | ✅ |
| 1967 | [Number of Strings That Appear as Substrings in Word](problems/1967-number-of-strings-that-appear-as-substrings-in-word.md) | Easy | Array, String | 7.9% | 30.6% | ✅ |
| 1979 | [Find Greatest Common Divisor of Array](problems/1979-find-greatest-common-divisor-of-array.md) | Easy | Array, Math, Number Theory | 100.0% | 21.5% | ✅ |
| 2029 | [Stone Game IX](problems/2029-stone-game-ix.md) | Medium | Array, Math, Greedy | 83.0% | 8.2% | ✅ |
| 2058 | [Find the Minimum and Maximum Number of Nodes Between Critical Points](problems/2058-find-the-minimum-and-maximum-number-of-nodes-between-critical-points.md) | Medium | Linked List | 60.5% | 75.1% | ✅ |
| 2063 | [Vowels of All Substrings](problems/2063-vowels-of-all-substrings.md) | Medium | Math, String, Dynamic Programming | 5.0% | 100.0% | ✅ |
| 2078 | [Two Furthest Houses With Different Colors](problems/2078-two-furthest-houses-with-different-colors.md) | Easy | Array, Greedy | 100.0% | 65.9% | ✅ |
| 2089 | [Find Target Indices After Sorting Array](problems/2089-find-target-indices-after-sorting-array.md) | Easy | Array, Binary Search, Sorting | 100.0% | 67.0% | ✅ |
| 2091 | [Removing Minimum and Maximum From Array](problems/2091-removing-minimum-and-maximum-from-array.md) | Medium | Array, Greedy | 96.7% | 44.2% | ✅ |
| 2095 | [Delete the Middle Node of a Linked List](problems/2095-delete-the-middle-node-of-a-linked-list.md) | Medium | Linked List, Two Pointers | 68.6% | 70.5% | ✅ |
| 2124 | [Check if All A's Appears Before All B's](problems/2124-check-if-all-as-appears-before-all-bs.md) | Easy | String | 100.0% | 19.1% | ✅ |
| 2126 | [Destroying Asteroids](problems/2126-destroying-asteroids.md) | Medium | Array, Greedy, Sorting | 31.7% | 23.8% | ✅ |
| 2130 | [Maximum Twin Sum of a Linked List](problems/2130-maximum-twin-sum-of-a-linked-list.md) | Medium | Linked List, Two Pointers, Stack | 32.8% | 27.7% | ✅ |
| 2144 | [Minimum Cost of Buying Candies With Discount](problems/2144-minimum-cost-of-buying-candies-with-discount.md) | Easy | Array, Greedy, Sorting | 53.5% | 61.9% | ✅ |
| 2161 | [Partition Array According to Given Pivot](problems/2161-partition-array-according-to-given-pivot.md) | Medium | Array, Two Pointers, Simulation | 99.6% | 28.9% | ✅ |
| 2196 | [Create Binary Tree From Descriptions](problems/2196-create-binary-tree-from-descriptions.md) | Medium | Array, Hash Table, Tree | 79.3% | 30.0% | ✅ |
| 2243 | [Calculate Digit Sum of a String](problems/2243-calculate-digit-sum-of-a-string.md) | Easy | String, Simulation | 100.0% | 67.4% | ✅ |
| 2256 | [Minimum Average Difference](problems/2256-minimum-average-difference.md) | Medium | Array, Prefix Sum | — | — | ✅ |
| 2265 | [Count Nodes Equal to Average of Subtree](problems/2265-count-nodes-equal-to-average-of-subtree.md) | Medium | Tree, Depth-First Search, Binary Tree | 75.8% | 40.3% | ✅ |
| 2266 | [Count Number of Texts](problems/2266-count-number-of-texts.md) | Medium | Hash Table, Math, String | 6.7% | 40.6% | ✅ |
| 2269 | [Find the K-Beauty of a Number](problems/2269-find-the-k-beauty-of-a-number.md) | Easy | Math, String, Sliding Window | 100.0% | 35.2% | ✅ |
| 2295 | [Replace Elements in an Array](problems/2295-replace-elements-in-an-array.md) | Medium | Array, Hash Table, Simulation | 80.32% | 27.17% | ✅ |
| 2333 | [Minimum Sum of Squared Difference](problems/2333-minimum-sum-of-squared-difference.md) | Medium | Greedy, Counting, Array | 53.7% | 34.0% | ✅ |
| 2409 | [Count Days Spent Together](problems/2409-count-days-spent-together.md) | Easy | Math, String | 100.0% | 48.3% | ✅ |
| 2515 | [Shortest Distance to Target String in a Circular Array](problems/2515-shortest-distance-to-target-string-in-a-circular-array.md) | Easy | Array, String | 100.0% | 24.8% | ✅ |
| 2553 | [Separate the Digits in an Array](problems/2553-separate-the-digits-in-an-array.md) | Easy | Array, Simulation | 7.4% | 34.5% | ✅ |
| 2567 | [Minimum Score by Changing Two Elements](problems/2567-minimum-score-by-changing-two-elements.md) | Medium | Array, Greedy, Sorting | 50.3% | 28.1% | ✅ |
| 2574 | [Left and Right Sum Differences](problems/2574-left-and-right-sum-differences.md) | Easy | Array, Prefix Sum | 17.2% | 61.0% | ✅ |
| 2685 | [Count the Number of Complete Components](problems/2685-count-the-number-of-complete-components.md) | Medium | Depth-First Search, Breadth-First Search, Union-Find | 31.4% | 17.2% | ✅ |
| 2747 | [Count Zero Request Servers](problems/2747-count-zero-request-servers.md) | Medium | Sliding Window, Sorting, Hash Table | 31.9% | 56.0% | ✅ |
| 2778 | [Sum of Squares of Special Elements](problems/2778-sum-of-squares-of-special-elements.md) | Easy | Array, Enumeration | 100.0% | 87.3% | ✅ |
| 2784 | [Check if Array is Good](problems/2784-check-if-array-is-good.md) | Easy | Array, Hash Table, Sorting | 100.0% | 81.8% | ✅ |
| 2833 | [Furthest Point From Origin](problems/2833-furthest-point-from-origin.md) | Easy | String, Counting | 100.0% | 7.0% | ✅ |
| 2839 | [Check if Strings Can be Made Equal With Operations I](problems/2839-check-if-strings-can-be-made-equal-with-operations-i.md) | Easy | String | 100.0% | 37.3% | ✅ |
| 2840 | [Check if Strings Can be Made Equal With Operations II](problems/2840-check-if-strings-can-be-made-equal-with-operations-ii.md) | Medium | Hash Table, String, Sorting | 54.9% | 18.1% | ✅ |
| 2877 | [Create a DataFrame from List](problems/2877-create-a-dataframe-from-list.md) | Easy | — | 5.1% | 100.0% | ✅ |
| 2878 | [Get the Size of a DataFrame](problems/2878-get-the-size-of-a-dataframe.md) | Easy | — | 5.3% | 100.0% | ✅ |
| 2879 | [Display the First Three Rows](problems/2879-display-the-first-three-rows.md) | Easy | — | 5.3% | 100.0% | ✅ |
| 2880 | [Select Data](problems/2880-select-data.md) | Easy | — | 5.1% | 100.0% | ✅ |
| 2881 | [Create a New Column](problems/2881-create-a-new-column.md) | Easy | — | 5.1% | 100.0% | ✅ |
| 2882 | [Drop Duplicate Rows](problems/2882-drop-duplicate-rows.md) | Easy | — | 5.0% | 100.0% | ✅ |
| 2883 | [Drop Missing Data](problems/2883-drop-missing-data.md) | Easy | — | 5.2% | 100.0% | ✅ |
| 2884 | [Modify Columns](problems/2884-modify-columns.md) | Easy | — | 5.2% | 100.0% | ✅ |
| 2885 | [Rename Columns](problems/2885-rename-columns.md) | Easy | — | 5.1% | 100.0% | ✅ |
| 2886 | [Change Data Type](problems/2886-change-data-type.md) | Easy | — | 5.2% | 100.0% | ✅ |
| 2887 | [Fill Missing Data](problems/2887-fill-missing-data.md) | Easy | — | 5.0% | 100.0% | ✅ |
| 2888 | [Reshape Data: Concatenate](problems/2888-reshape-data-concatenate.md) | Easy | — | 5.1% | 100.0% | ✅ |
| 2889 | [Reshape Data: Pivot](problems/2889-reshape-data-pivot.md) | Easy | — | 5.2% | 100.0% | ✅ |
| 2890 | [Reshape Data: Melt](problems/2890-reshape-data-melt.md) | Easy | — | 5.0% | 100.0% | ✅ |
| 2891 | [Method Chaining](problems/2891-method-chaining.md) | Easy | — | 5.0% | 100.0% | ✅ |
| 2904 | [Shortest and Lexicographically Smallest Beautiful String](problems/2904-shortest-and-lexicographically-smallest-beautiful-string.md) | Medium | String, Sliding Window | 18.1% | 79.4% | ✅ |
| 2913 | [Subarrays Distinct Element Sum of Squares I](problems/2913-subarrays-distinct-element-sum-of-squares-i.md) | Easy | Array, Hash Table, Binary Indexed Tree | 21.5% | 28.3% | ✅ |
| 2914 | [Minimum Number of Changes to Make Binary String Beautiful](problems/2914-minimum-number-of-changes-to-make-binary-string-beautiful.md) | Medium | String | 44.1% | 69.4% | ✅ |
| 2958 | [Length of Longest Subarray With at Most K Frequency](problems/2958-length-of-longest-subarray-with-at-most-k-frequency.md) | Medium | Array, Hash Table, Sliding Window | 92.7% | 51.4% | ✅ |
| 2996 | [Smallest Missing Integer Greater Than Sequential Prefix Sum](problems/2996-smallest-missing-integer-greater-than-sequential-prefix-sum.md) | Easy | Array, Hash Table, Sorting | 100.0% | 9.5% | ✅ |
| 3014 | [Minimum Number of Pushes to Type Word I](problems/3014-minimum-number-of-pushes-to-type-word-i.md) | Easy | Math, String, Greedy | 100.0% | 8.1% | ✅ |
| 3016 | [Minimum Number of Pushes to Type Word II](problems/3016-minimum-number-of-pushes-to-type-word-ii.md) | Medium | Hash Table, String, Greedy | 55.3% | 86.3% | ✅ |
| 3069 | [Distribute Elements Into Two Arrays I](problems/3069-distribute-elements-into-two-arrays-i.md) | Easy | Array, Two Pointers, Simulation | 100.0% | 9.6% | ✅ |
| 3090 | [Maximum Length Substring With Two Occurrences](problems/3090-maximum-length-substring-with-two-occurrences.md) | Easy | Hash Table, String, Sliding Window | 100.0% | 68.3% | ✅ |
| 3105 | [Longest Strictly Increasing or Strictly Decreasing Subarray](problems/3105-longest-strictly-increasing-or-strictly-decreasing-subarray.md) | Easy | Array | 80.9% | 91.4% | ✅ |
| 3116 | [Kth Smallest Amount With Single Denomination Combination](problems/3116-kth-smallest-amount-with-single-denomination-combination.md) | Hard | Array, Math, Binary Search | 26.9% | 75.2% | ✅ |
| 3120 | [Count the Number of Special Characters I](problems/3120-count-the-number-of-special-characters-i.md) | Easy | Hash Table, String | 24.9% | 71.5% | ✅ |
| 3121 | [Count the Number of Special Characters II](problems/3121-count-the-number-of-special-characters-ii.md) | Medium | Hash Table, String | 44.6% | 6.4% | ✅ |
| 3300 | [Minimum Element After Replacement With Digit Sum](problems/3300-minimum-element-after-replacement-with-digit-sum.md) | Easy | Array, Math | 34.4% | 36.5% | ✅ |
| 3312 | [Sorted GCD Pair Queries](problems/3312-sorted-gcd-pair-queries.md) | Hard | Array, Hash Table, Math | 22.9% | 5.1% | ✅ |
| 3345 | [Smallest Divisible Digit Product I](problems/3345-smallest-divisible-digit-product-i.md) | Easy | Math, Enumeration | 22.5% | 17.5% | ✅ |
| 3360 | [Stone Removal Game](problems/3360-stone-removal-game.md) | Easy | Math, Simulation | 100.0% | 41.8% | ✅ |
| 3364 | [Minimum Positive Sum Subarray](problems/3364-minimum-positive-sum-subarray.md) | Easy | Prefix Sum, Sliding Window | 85.7% | 31.3% | ✅ |
| 3411 | [Maximum Subarray With Equal Products](problems/3411-maximum-subarray-with-equal-products.md) | Easy | Math, Number Theory, Sliding Window | 45.8% | 82.1% | ✅ |
| 3471 | [Find the Largest Almost Missing Integer](problems/3471-find-the-largest-almost-missing-integer.md) | Easy | Array, Hash Table | 100.0% | 21.9% | ✅ |
| 3483 | [Unique 3-Digit Even Numbers](problems/3483-unique-3-digit-even-numbers.md) | Easy | Array, Hash Table, Recursion | 90.1% | 23.3% | ✅ |
| 3498 | [Reverse Degree of a String](problems/3498-reverse-degree-of-a-string.md) | Easy | String, Simulation | 77.8% | 8.7% | ✅ |
| 3513 | [Number of Unique XOR Triplets I](problems/3513-number-of-unique-xor-triplets-i.md) | Medium | Array, Math, Bit Manipulation | 19.7% | 10.6% | ✅ |
| 3517 | [Smallest Palindromic Rearrangement I](problems/3517-smallest-palindromic-rearrangement-i.md) | Medium | String, Sorting, Counting Sort | 55.3% | 93.7% | ✅ |
| 3532 | [Path Existence Queries in a Graph I](problems/3532-path-existence-queries-in-a-graph-i.md) | Medium | Array, Hash Table, Binary Search | 76.8% | 92.3% | ✅ |
| 3536 | [Maximum Product of Two Digits](problems/3536-maximum-product-of-two-digits.md) | Easy | Math, Sorting | 100.0% | 65.7% | ✅ |
| 3545 | [Minimum Deletions for At Most K Distinct Characters](problems/3545-minimum-deletions-for-at-most-k-distinct-characters.md) | Easy | Hash Table, String, Greedy, Sorting, Counting | 63.41% | 19.54% | ✅ |
| 3550 | [Smallest Index With Digit Sum Equal to Index](problems/3550-smallest-index-with-digit-sum-equal-to-index.md) | Easy | Array, Math | 100.0% | 46.6% | ✅ |
| 3558 | [Number of Ways to Assign Edge Weights I](problems/3558-number-of-ways-to-assign-edge-weights-i.md) | Medium | Math, Tree, Depth-First Search | 27.7% | 13.3% | ✅ |
| 3612 | [Process String with Special Operations I](problems/3612-process-string-with-special-operations-i.md) | Medium | String, Simulation | 71.1% | 73.0% | ✅ |
| 3614 | [Process String with Special Operations II](problems/3614-process-string-with-special-operations-ii.md) | Hard | String, Simulation | 89.4% | 61.3% | ✅ |
| 3622 | [Check Divisibility by Digit Sum and Product](problems/3622-check-divisibility-by-digit-sum-and-product.md) | Easy | Math | 100.0% | 45.4% | ✅ |
| 3633 | [Earliest Finish Time for Land and Water Rides I](problems/3633-earliest-finish-time-for-land-and-water-rides-i.md) | Easy | Array, Two Pointers, Binary Search | 48.6% | 27.4% | ✅ |
| 3635 | [Earliest Finish Time for Land and Water Rides II](problems/3635-earliest-finish-time-for-land-and-water-rides-ii.md) | Medium | Array, Two Pointers, Binary Search | 28.2% | 30.2% | ✅ |
| 3643 | [Flip Square Submatrix Vertically](problems/3643-flip-square-submatrix-vertically.md) | Easy | Array, Two Pointers, Matrix | 3.8% | 11.2% | ✅ |
| 3653 | [XOR After Range Multiplication Queries I](problems/3653-xor-after-range-multiplication-queries-i.md) | Medium | Array, Divide and Conquer, Simulation | 62.5% | 41.7% | ✅ |
| 3658 | [GCD of Odd and Even Sums](problems/3658-gcd-of-odd-and-even-sums.md) | Easy | Math, Number Theory | 100.0% | 63.1% | ✅ |
| 3689 | [Maximum Total Subarray Value I](problems/3689-maximum-total-subarray-value-i.md) | Medium | Array, Greedy | 71.6% | 66.3% | ✅ |
| 3693 | [Climbing Stairs II](problems/3693-climbing-stairs-ii.md) | Medium | Dynamic Programming | 18.2% | 71.7% | ✅ |
| 3699 | [Number of ZigZag Arrays I](problems/3699-number-of-zigzag-arrays-i.md) | Hard | Dynamic Programming, Prefix Sum | 39.9% | 40.6% | ✅ |
| 3702 | [Longest Subsequence With Non-Zero Bitwise XOR](problems/3702-longest-subsequence-with-non-zero-bitwise-xor.md) | Medium | Array, Bit Manipulation | 91.5% | 76.7% | ✅ |
| 3718 | [Smallest Missing Multiple of K](problems/3718-smallest-missing-multiple-of-k.md) | Easy | Array, Hash Table | 100.0% | 33.7% | ✅ |
| 3731 | [Find Missing Elements](problems/3731-find-missing-elements.md) | Easy | Array, Hash Table, Sorting | 69.8% | 66.0% | ✅ |
| 3736 | [Minimum Moves to Equal Array Elements III](problems/3736-minimum-moves-to-equal-array-elements-iii.md) | Easy | Array, Math | 100.0% | 26.3% | ✅ |
| 3737 | [Count Subarrays With Majority Element I](problems/3737-count-subarrays-with-majority-element-i.md) | Medium | Array, Hash Table, Divide and Conquer | 73.4% | 53.9% | ✅ |
| 3740 | [Minimum Distance Between Three Equal Elements I](problems/3740-minimum-distance-between-three-equal-elements-i.md) | Easy | Array, Hash Table | 50.5% | 17.7% | ✅ |
| 3741 | [Minimum Distance Between Three Equal Elements II](problems/3741-minimum-distance-between-three-equal-elements-ii.md) | Medium | Array, Hash Table | 83.0% | 52.7% | ✅ |
| 3751 | [Total Waviness of Numbers in Range I](problems/3751-total-waviness-of-numbers-in-range-i.md) | Medium | Math, Dynamic Programming, Enumeration | 61.0% | 26.3% | ✅ |
| 3754 | [Concatenate Non-Zero Digits and Multiply by Sum I](problems/3754-concatenate-non-zero-digits-and-multiply-by-sum-i.md) | Easy | Math | 11.1% | 30.9% | ✅ |
| 3756 | [Concatenate Non-Zero Digits and Multiply by Sum II](problems/3756-concatenate-non-zero-digits-and-multiply-by-sum-ii.md) | Medium | Math, String, Prefix Sum | 23.5% | 67.7% | ✅ |
| 3783 | [Mirror Distance of an Integer](problems/3783-mirror-distance-of-an-integer.md) | Easy | Math | 100.0% | 28.6% | ✅ |
| 3838 | [Weighted Word Mapping](problems/3838-weighted-word-mapping.md) | Easy | Array, String, Simulation | 99.6% | 15.1% | ✅ |
| 3842 | [Toggle Light Bulbs](problems/3842-toggle-light-bulbs.md) | Easy | Array, Hash Table, Sorting, Simulation | 86.84% | 8.65% | ✅ |
| 3867 | [Sum of GCD of Formed Pairs](problems/3867-sum-of-gcd-of-formed-pairs.md) | Medium | Array, Math, Two Pointers | 81.3% | 5.8% | ✅ |
| 3870 | [Count Commas in Range](problems/3870-count-commas-in-range.md) | Easy | Math | 100.0% | 31.7% | ✅ |
| 3871 | [Count Commas in Range II](problems/3871-count-commas-in-range-ii.md) | Medium | Math | 100.0% | 38.8% | ✅ |
| 3875 | [Construct Uniform Parity Array I](problems/3875-construct-uniform-parity-array-i.md) | Easy | Array, Math | 100.0% | 6.6% | ✅ |
| 3876 | [Construct Uniform Parity Array II](problems/3876-construct-uniform-parity-array-ii.md) | Medium | Array, Math | 97.6% | 52.6% | ✅ |
| 3894 | [Traffic Signal Color](problems/3894-traffic-signal-color.md) | Easy | Math, String, Simulation | 100.0% | 49.19% | ✅ |
| 3903 | [Smallest Stable Index I](problems/3903-smallest-stable-index-i.md) | Easy | Array, Prefix Sum | 26.9% | 15.8% | ✅ |
| 3904 | [Smallest Stable Index II](problems/3904-smallest-stable-index-ii.md) | Medium | Array, Prefix Sum | 54.6% | 8.8% | ✅ |
| 3954 | [Sum of Compatible Numbers in Range I](problems/3954-sum-of-compatible-numbers-in-range-i.md) | Easy | Dynamic Programming, Bit Manipulation, Enumeration | 52.1% | 32.9% | ✅ |
| 3963 | [Create Grid With Exactly One Path](problems/3963-create-grid-with-exactly-one-path.md) | Easy | — | 73.1% | 18.3% | ✅ |
| 3964 | [Minimum Lights to Illuminate a Road](problems/3964-minimum-lights-to-illuminate-a-road.md) | Medium | Array, Prefix Sum | 24.14% | 60.30% | ✅ |
<!-- index:end -->

## Patterns learned

| Pattern | Problems |
|---|---|
| Counter / balance for parentheses | 921, 1021, 678 |
| Stack of indices | 678 |
| Backtracking with pruning | 22 |
| Counting array / hash map | 383, 387, 389, 2333, 2295, 3545 |
| Two pointers | 344, 83, 1961 |
| Fast & slow pointers (Floyd) | 202 |
| Sliding window | 219, 2747 |
| Binary search (indices or answer values) | 367, 1385, 1201 |
| Prefix sums / products | 3364, 1352, 2256 |
| Interval reach sweep (Jump-Game style) | 3964 |
| Monotonic stack | 496 |
| Dynamic programming | 3693 |
| Bit manipulation, XOR | 190, 389, 3842 (set `^`), 672 (button parity masks) |
| Math tricks (Horner, digital root, inclusion–exclusion, divisor parity) | 171, 258, 326, 1201, 319 |

## Recurring mistakes to watch

- Statement order: using a value after resetting it (`k = 0` too early), reading a bit after shifting it away.
- Off-by-one: 1-indexed statements vs 0-indexed lists; inclusive vs exclusive slice ends.
- Loop variable confusion: iterating values when indices were meant (`for j in row`), comparing an index with a time.
- Typos that still run: `j-1` vs `j-i`, `** d` vs `** 2`.
- O(n) operations hidden in loops: `list.remove`, `x in list`, slicing.
- "Best per key" stored with `=` instead of `max`: a later, worse value overwrites a better one.
- Falling off the end of a `-> bool` function returns `None`; add the final `return`.
- Negative slice bounds: `[:len - k]` with `k > len` slices from the end instead of giving nothing.
- Tests that only cover the "best answer starts at index 0" case.

## Adding a new problem

Copy [`TEMPLATE.md`](TEMPLATE.md) to `problems/NNNN-title-slug.md`, fill it in, and add a row above.
