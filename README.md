# Coding Chronicles

My collection of LeetCode solutions in Python and C++. I use this repository to revisit problems by technique and compare how the same idea works in different settings.

[LeetCode profile](https://leetcode.com/u/Koppala_devi_sri_charan/) · [CodeChef profile](https://www.codechef.com/users/sricharan10) · [All solutions by topic](#solutions-by-topic)

## From first submission to revision

The [original submissions](https://github.com/sricharankoppala/Coding-Chronicles/tree/5a2fb798f60cb66570dbb45e273ebfe7e6a865d8) are preserved for comparison. These AI-assisted revisions include local tests and short explanations of the tradeoffs.

| Problem | First approach | Revised approach |
| --- | --- | --- |
| [Two Sum](1-two-sum/two-sum.py) | Check every pair in O(n²) time. | Store earlier indices by value. Looking up the complement before inserting handles duplicates such as `[3, 3]` without reusing an index. Expected O(n) time and O(n) space. |
| [Median of Two Sorted Arrays](4-median-of-two-sorted-arrays/median-of-two-sorted-arrays.py) | Copy both arrays and sort. | Binary search the shorter array for a cut where neither left side exceeds the other right side. O(log(1 + min(m, n))) time and O(1) space. |
| [Left and Right Sum Differences](2714-left-and-right-sum-differences/left-and-right-sum-differences.py) | Store both prefix and suffix arrays. | Subtract the current value from the right sum, record the difference, then add it to the left. Only two running sums are needed. |
| [Pass the Pillow](2645-pass-the-pillow/pass-the-pillow.py) | Simulate every second. | Divide the time by the length of a trip. The quotient tells you the direction and the remainder gives the offset. O(1) time and space. |

## Two ways to use binary search

In [Binary Search](792-binary-search/binary-search.py), I look for a target in a sorted list. In [Koko Eating Bananas](907-koko-eating-bananas/koko-eating-bananas.py), I search over possible speeds. Once a speed is fast enough, every higher speed also works. That lets me keep narrowing the range until I find the slowest speed that meets the deadline.

For piles `[3, 6, 7, 11]` and a limit of 8 hours, the turning point is **4 bananas per hour**.

| Speed | Hours per pile | Total | Within 8 hours? |
| ---: | --- | ---: | --- |
| 3 | 1 + 2 + 3 + 4 | 10 | No |
| 4 | 1 + 2 + 2 + 3 | 8 | Yes |
| 5 | 1 + 2 + 2 + 3 | 8 | Yes |

## Other techniques

| Solution | Key idea | Time | Extra space |
| --- | --- | --- | --- |
| [Sorted and Rotated](1878-check-if-array-is-sorted-and-rotated/check-if-array-is-sorted-and-rotated.py) | Count drops between neighbors, including the last and first elements. | O(n) | O(1) |
| [Subarrays With Loose Bounds](4391-count-subarrays-with-loose-bounds/count-subarrays-with-loose-bounds.py) | Each valid run of length k adds k subarrays ending at the current position. | O(n) | O(1) |
| [Baseball Game](682-baseball-game/baseball-game.py) | Treat the score history as a stack so the last score can be undone. | O(n) | O(n) |
| [Left and Right Sum Differences](2714-left-and-right-sum-differences/left-and-right-sum-differences.py) | Keep running sums on both sides of the current element. | O(n) | O(1) excluding output |
| [Split Array by Prime Indices](3936-split-array-by-prime-indices/split-array-by-prime-indices.py) | Mark prime indices with a sieve, then add the two groups separately. | O(n log log n) | O(n) |
| [Pow(x, n)](50-powx-n/powx-n.py) | Square the base and halve the remaining exponent at each step. | O(log(1 + abs(n))) | O(1) |

## Solutions by topic

Each link opens the implementation. The problem statement is in the same folder. Some folders in this repository contain only a statement and are omitted from this index.

<details>
<summary><strong>Arrays and scans</strong></summary>

- [Two Sum](1-two-sum/two-sum.py)
- [Median of Two Sorted Arrays](4-median-of-two-sorted-arrays/median-of-two-sorted-arrays.py)
- [Find Minimum in Rotated Sorted Array II](154-find-minimum-in-rotated-sorted-array-ii/find-minimum-in-rotated-sorted-array-ii.py)
- [Check if Array Is Sorted and Rotated](1878-check-if-array-is-sorted-and-rotated/check-if-array-is-sorted-and-rotated.py)
- [Find the Peaks](3221-find-the-peaks/find-the-peaks.py)
- [Sum of Good Numbers](3723-sum-of-good-numbers/sum-of-good-numbers.py)
- [Minimum Moves to Equal Array Elements III](4116-minimum-moves-to-equal-array-elements-iii/minimum-moves-to-equal-array-elements-iii.py)
- [Count Dominant Elements](4485-count-dominant-elements/count-dominant-elements.py)

</details>

<details>
<summary><strong>Search and running sums</strong></summary>

- [Binary Search](792-binary-search/binary-search.py)
- [Koko Eating Bananas](907-koko-eating-bananas/koko-eating-bananas.py)
- [Left and Right Sum Differences](2714-left-and-right-sum-differences/left-and-right-sum-differences.py)
- [Count Subarrays With Loose Bounds](4391-count-subarrays-with-loose-bounds/count-subarrays-with-loose-bounds.py)

</details>

<details>
<summary><strong>Stacks, sets, and dictionaries</strong></summary>

- [Baseball Game](682-baseball-game/baseball-game.py)
- [Toggle Light Bulbs](4212-toggle-light-bulbs/toggle-light-bulbs.py)
- [Find the Mirror Exception](4487-find-the-mirror-exception/find-the-mirror-exception.py)

</details>

<details>
<summary><strong>Strings and digits</strong></summary>

- [Total Character Score](4510-total-character-score/total-character-score.py)
- [Replace All Digits with Characters](1954-replace-all-digits-with-characters/replace-all-digits-with-characters.py)
- [Check if All A’s Appear Before All B’s](2243-check-if-all-as-appears-before-all-bs/check-if-all-as-appears-before-all-bs.py)
- [Calculate Digit Sum of a String](2361-calculate-digit-sum-of-a-string/calculate-digit-sum-of-a-string.py)
- [Concatenation of Consecutive Binary Numbers](1800-concatenation-of-consecutive-binary-numbers/concatenation-of-consecutive-binary-numbers.py)

</details>

<details>
<summary><strong>Math and bit operations</strong></summary>

- [Pow(x, n)](50-powx-n/powx-n.py)
- [Sqrt(x)](69-sqrtx/sqrtx.py)
- [Super Pow](372-super-pow/super-pow.py)
- [Count Odd Numbers in an Interval Range (C++)](1630-count-odd-numbers-in-an-interval-range/count-odd-numbers-in-an-interval-range.cpp)
- [Number of Subarrays With GCD Equal to K](2546-number-of-subarrays-with-gcd-equal-to-k/number-of-subarrays-with-gcd-equal-to-k.py)
- [Split Array by Prime Indices](3936-split-array-by-prime-indices/split-array-by-prime-indices.py)
- [Count Consistent Subarrays I](4476-count-consistent-subarrays-i/count-consistent-subarrays-i.py)

</details>

<details>
<summary><strong>Simulation and grids</strong></summary>

- [Pass the Pillow](2645-pass-the-pillow/pass-the-pillow.py)
- [Snake in Matrix](3533-snake-in-matrix/snake-in-matrix.py)
- [Stone Removal Game](3625-stone-removal-game/stone-removal-game.py)
- [Traffic Signal Color](4275-traffic-signal-color/traffic-signal-color.py)
- [Score Validator](4281-score-validator/score-validator.py)
- [Last Visited Cell in a Directional Grid](4456-last-visited-cell-in-a-directional-grid/last-visited-cell-in-a-directional-grid.py)

</details>

## Run the tests

Use Python 3.9+ from the repository root. The [test suite](tests/test_solutions.py) loads each solution directly, runs sample cases and checks edge cases such as duplicate values, empty partitions and large inputs.

```sh
python -m unittest discover -s tests -v
```

For C++, compile the [test harness](tests/count_odds.cpp) with a C++17 compiler. It checks the constant-time formula against an inclusive loop over small intervals and a large boundary case.

```sh
g++ -std=c++17 -Wall -Wextra -pedantic tests/count_odds.cpp -o count-odds
./count-odds
```

[GitHub Actions](https://github.com/sricharankoppala/Coding-Chronicles/actions/workflows/tests.yml) runs both checks on pushes and pull requests to `main`.
