# Coding Chronicles

LeetCode practice in Python and C++. This snapshot covers **38 problems** with 30 Python submissions, one C++ submission and seven statements awaiting a solution.

## A short practice route

1. Start with [Binary Search](792-binary-search/). What does each endpoint mean when the loop stops?
2. Apply the same idea to [Koko Eating Bananas](907-koko-eating-bananas/). A faster eating speed never increases the hours needed.
3. Try [Count Subarrays With Loose Bounds](4391-count-subarrays-with-loose-bounds/). Each valid suffix contributes one more subarray to the running count.
4. Compare [Split Array by Prime Indices](3936-split-array-by-prime-indices/) with trial division. Marking multiples from each prime’s square avoids repeated work.

## Compare approaches

The original submissions stay in their synced folders. [Alternative implementations](alternatives.py) show how a different choice of data structure or search range affects running time.

| Problem | Original approach | Alternative | Extra space of alternative |
| --- | --- | --- | --- |
| [Two Sum](1-two-sum/) | Check all pairs, O(n²) | Hash map, O(n) expected | O(n) |
| [Count Odd Numbers in an Interval Range](1630-count-odd-numbers-in-an-interval-range/) | Scan the interval | Count odd prefixes, O(1) | O(1) |
| [Sqrt(x)](69-sqrtx/) | Try consecutive roots, O(√x) | Binary search, O(log(x + 1)) | O(1) |
| [Median of Two Sorted Arrays](4-median-of-two-sorted-arrays/) | Combine and sort both arrays | Partition the shorter array, O(log(min(m, n) + 2)) | O(1) |

For Two Sum, look up the complement **before** inserting the current value. On `[3, 3]` with target `6`, that prevents using index 0 twice.

## Run the checks

From the repository root, use Python 3.10 or newer. No third-party dependencies are required.

```bash
python -m unittest -v test_practice
```

The [tests](test_practice.py) read examples from the Python problem statements, supply the judge imports and check the alternatives against reference results. C++ submissions run separately in the judge. The examples cover typical inputs and do not measure speed or prove correctness on hidden cases.

## Problem index

Folder numbers come from the sync tool. Use the title to open a statement and the language to open the submission.

| Problem | Difficulty | Submission |
| --- | --- | --- |
| [Add Binary](67-add-binary/README.md) | Easy | Statement only |
| [Baseball Game](682-baseball-game/README.md) | Easy | [Python](682-baseball-game/baseball-game.py) |
| [Binary Search](792-binary-search/README.md) | Easy | [Python](792-binary-search/binary-search.py) |
| [Calculate Digit Sum of a String](2361-calculate-digit-sum-of-a-string/README.md) | Easy | [Python](2361-calculate-digit-sum-of-a-string/calculate-digit-sum-of-a-string.py) |
| [Check if All A's Appears Before All B's](2243-check-if-all-as-appears-before-all-bs/README.md) | Easy | [Python](2243-check-if-all-as-appears-before-all-bs/check-if-all-as-appears-before-all-bs.py) |
| [Check if Array Is Sorted and Rotated](1878-check-if-array-is-sorted-and-rotated/README.md) | Easy | [Python](1878-check-if-array-is-sorted-and-rotated/check-if-array-is-sorted-and-rotated.py) |
| [Concatenation of Consecutive Binary Numbers](1800-concatenation-of-consecutive-binary-numbers/README.md) | Medium | [Python](1800-concatenation-of-consecutive-binary-numbers/concatenation-of-consecutive-binary-numbers.py) |
| [Count Consistent Subarrays I](4476-count-consistent-subarrays-i/README.md) | Easy | [Python](4476-count-consistent-subarrays-i/count-consistent-subarrays-i.py) |
| [Count Dominant Elements](4485-count-dominant-elements/README.md) | Easy | [Python](4485-count-dominant-elements/count-dominant-elements.py) |
| [Count Odd Numbers in an Interval Range](1630-count-odd-numbers-in-an-interval-range/README.md) | Easy | [C++](1630-count-odd-numbers-in-an-interval-range/count-odd-numbers-in-an-interval-range.cpp) |
| [Count Subarrays With Loose Bounds](4391-count-subarrays-with-loose-bounds/README.md) | Medium | [Python](4391-count-subarrays-with-loose-bounds/count-subarrays-with-loose-bounds.py) |
| [Count the Number of Consistent Strings](1786-count-the-number-of-consistent-strings/README.md) | Easy | Statement only |
| [Find Minimum in Rotated Sorted Array II](154-find-minimum-in-rotated-sorted-array-ii/README.md) | Hard | [Python](154-find-minimum-in-rotated-sorted-array-ii/find-minimum-in-rotated-sorted-array-ii.py) |
| [Find the Maximum Achievable Number](2812-find-the-maximum-achievable-number/README.md) | Easy | Statement only |
| [Find the Mirror Exception](4487-find-the-mirror-exception/README.md) | Easy | [Python](4487-find-the-mirror-exception/find-the-mirror-exception.py) |
| [Find the Peaks](3221-find-the-peaks/README.md) | Easy | [Python](3221-find-the-peaks/find-the-peaks.py) |
| [Koko Eating Bananas](907-koko-eating-bananas/README.md) | Medium | [Python](907-koko-eating-bananas/koko-eating-bananas.py) |
| [Last Visited Cell in a Directional Grid](4456-last-visited-cell-in-a-directional-grid/README.md) | Medium | [Python](4456-last-visited-cell-in-a-directional-grid/last-visited-cell-in-a-directional-grid.py) |
| [Left and Right Sum Differences](2714-left-and-right-sum-differences/README.md) | Easy | [Python](2714-left-and-right-sum-differences/left-and-right-sum-differences.py) |
| [Median of Two Sorted Arrays](4-median-of-two-sorted-arrays/README.md) | Hard | [Python](4-median-of-two-sorted-arrays/median-of-two-sorted-arrays.py) |
| [Minimum Moves to Equal Array Elements II](462-minimum-moves-to-equal-array-elements-ii/README.md) | Medium | Statement only |
| [Minimum Moves to Equal Array Elements III](4116-minimum-moves-to-equal-array-elements-iii/README.md) | Easy | [Python](4116-minimum-moves-to-equal-array-elements-iii/minimum-moves-to-equal-array-elements-iii.py) |
| [Number of Subarrays With GCD Equal to K](2546-number-of-subarrays-with-gcd-equal-to-k/README.md) | Medium | [Python](2546-number-of-subarrays-with-gcd-equal-to-k/number-of-subarrays-with-gcd-equal-to-k.py) |
| [Pass the Pillow](2645-pass-the-pillow/README.md) | Easy | [Python](2645-pass-the-pillow/pass-the-pillow.py) |
| [Pow(x, n)](50-powx-n/README.md) | Medium | [Python](50-powx-n/powx-n.py) |
| [Replace All Digits with Characters](1954-replace-all-digits-with-characters/README.md) | Easy | [Python](1954-replace-all-digits-with-characters/replace-all-digits-with-characters.py) |
| [Score Validator](4281-score-validator/README.md) | Easy | [Python](4281-score-validator/score-validator.py) |
| [Snake in Matrix](3533-snake-in-matrix/README.md) | Easy | [Python](3533-snake-in-matrix/snake-in-matrix.py) |
| [Split Array by Prime Indices](3936-split-array-by-prime-indices/README.md) | Medium | [Python](3936-split-array-by-prime-indices/split-array-by-prime-indices.py) |
| [Sqrt(x)](69-sqrtx/README.md) | Easy | [Python](69-sqrtx/sqrtx.py) |
| [Stone Removal Game](3625-stone-removal-game/README.md) | Easy | [Python](3625-stone-removal-game/stone-removal-game.py) |
| [Sum of Good Numbers](3723-sum-of-good-numbers/README.md) | Easy | [Python](3723-sum-of-good-numbers/sum-of-good-numbers.py) |
| [Super Pow](372-super-pow/README.md) | Medium | [Python](372-super-pow/super-pow.py) |
| [Toggle Light Bulbs](4212-toggle-light-bulbs/README.md) | Easy | [Python](4212-toggle-light-bulbs/toggle-light-bulbs.py) |
| [Two Sum](1-two-sum/README.md) | Easy | [Python](1-two-sum/two-sum.py) |
| [Two Sum II - Input Array Is Sorted](167-two-sum-ii-input-array-is-sorted/README.md) | Medium | Statement only |
| [Unique Morse Code Words](822-unique-morse-code-words/README.md) | Easy | Statement only |
| [Valid Palindrome](125-valid-palindrome/README.md) | Easy | Statement only |
