# HashMap LeetCode — Medium Problems
### Python Solutions & Explanations

> 17 medium-level problems across three categories: core interview patterns, transaction/analytics style, and advanced HashMap design problems.

---

## Table of Contents

### 🔹 Core Interview Patterns
1. [Group Anagrams](#1-group-anagrams)
2. [Top K Frequent Elements](#2-top-k-frequent-elements)
3. [Subarray Sum Equals K](#3-subarray-sum-equals-k)
4. [Longest Substring Without Repeating Characters](#4-longest-substring-without-repeating-characters)
5. [4Sum II](#5-4sum-ii)
6. [Continuous Subarray Sum](#6-continuous-subarray-sum)
7. [Count Number of Nice Subarrays](#7-count-number-of-nice-subarrays)

### 🔹 Transaction / Analytics Style
8. [Frequency of the Most Frequent Element](#8-frequency-of-the-most-frequent-element)
9. [Longest Consecutive Sequence](#9-longest-consecutive-sequence)
10. [Find All Anagrams in a String](#10-find-all-anagrams-in-a-string)
11. [Minimum Window Substring](#11-minimum-window-substring)
12. [Number of Subarrays with Sum K](#12-number-of-subarrays-with-sum-k)

### 🔹 Advanced HashMap Usage
13. [Time Based Key-Value Store](#13-time-based-key-value-store)
14. [Design Underground System](#14-design-underground-system)
15. [Insert Delete GetRandom O(1)](#15-insert-delete-getrandom-o1)

---

## 🔹 Core Interview Patterns

---

## 1. Group Anagrams

**Problem:** Given an array of strings, group the anagrams together. Return the groups in any order.

**Example:**
```
Input:  ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
```

---

### Approach 1: Sort Each Word as Key ✅ Most Common

**Intuition:** Anagrams produce the same string when sorted. Use the sorted string as the HashMap key to group them.

```python
from collections import defaultdict

def groupAnagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)

    for word in strs:
        key = tuple(sorted(word))   # "eat" → ('a','e','t')
        groups[key].append(word)

    return list(groups.values())
```

**Walkthrough:**
```
"eat" → ('a','e','t') → groups[('a','e','t')] = ["eat"]
"tea" → ('a','e','t') → groups[('a','e','t')] = ["eat","tea"]
"tan" → ('a','n','t') → groups[('a','n','t')] = ["tan"]
"ate" → ('a','e','t') → groups[('a','e','t')] = ["eat","tea","ate"]
...
```

- **Time:** O(n · k log k) — n words, each sorted in O(k log k)
- **Space:** O(n · k) — storing all words

---

### Approach 2: Character Frequency Array as Key ✅ Faster for Long Words

**Intuition:** Instead of sorting, count character frequencies. Represent them as a tuple of 26 counts — this is a unique fingerprint for each anagram group.

```python
from collections import defaultdict

def groupAnagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)

    for word in strs:
        freq = [0] * 26
        for c in word:
            freq[ord(c) - ord('a')] += 1
        groups[tuple(freq)].append(word)

    return list(groups.values())
```

- **Time:** O(n · k) — n words, each processed in O(k)
- **Space:** O(n · k)
- **Advantage:** Avoids sorting — better when words are long

---

### Approach 3: Prime Number Product as Key

**Intuition:** Assign a unique prime to each letter. The product of primes for a word's characters is unique per anagram group (by the Fundamental Theorem of Arithmetic).

```python
def groupAnagrams(strs: list[str]) -> list[list[str]]:
    primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]
    groups = defaultdict(list)

    for word in strs:
        key = 1
        for c in word:
            key *= primes[ord(c) - ord('a')]
        groups[key].append(word)

    return list(groups.values())
```

- **Time:** O(n · k)
- **Space:** O(n · k)
- **Risk:** Integer overflow for very long strings (Python handles big ints natively, so fine here)

---

### Complexity Comparison

| Approach | Time | Space | Notes |
|----------|------|-------|-------|
| Sort key | O(n·k log k) | O(n·k) | Simple, most readable |
| Freq array key | O(n·k) | O(n·k) | Optimal, no sort |
| Prime product | O(n·k) | O(n·k) | Clever but risky for large inputs |

---

## 2. Top K Frequent Elements

**Problem:** Given an integer array and an integer `k`, return the `k` most frequent elements.

**Example:**
```
Input:  nums = [1,1,1,2,2,3], k = 2
Output: [1, 2]
```

---

### Approach 1: HashMap + Heap ✅

**Intuition:** Count frequencies, then use a min-heap of size k to track the top k elements.

```python
import heapq
from collections import Counter

def topKFrequent(nums: list[int], k: int) -> list[int]:
    count = Counter(nums)
    # nlargest uses a heap internally
    return heapq.nlargest(k, count.keys(), key=count.get)
```

- **Time:** O(n log k)
- **Space:** O(n)

---

### Approach 2: Bucket Sort ✅ Optimal

**Intuition:** Create buckets indexed by frequency (1 to n). Place each number in its frequency bucket. Scan from the highest bucket downward to collect top k.

```python
from collections import Counter

def topKFrequent(nums: list[int], k: int) -> list[int]:
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]

    for num, freq in count.items():
        buckets[freq].append(num)

    result = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result

    return result
```

**Walkthrough:**
```
nums = [1,1,1,2,2,3], k=2
count = {1:3, 2:2, 3:1}
buckets = [[], [3], [2], [1], [], [], []]
                 ↑f=1  ↑f=2  ↑f=3

Scan right to left: freq=3 → [1], freq=2 → [1,2] → len==k → return [1,2] ✅
```

- **Time:** O(n)
- **Space:** O(n)

---

### Approach 3: Sort by Frequency

```python
from collections import Counter

def topKFrequent(nums: list[int], k: int) -> list[int]:
    count = Counter(nums)
    return sorted(count, key=count.get, reverse=True)[:k]
```

- **Time:** O(n log n)
- **Space:** O(n)

---

### Complexity Comparison

| Approach | Time | Space | Notes |
|----------|------|-------|-------|
| HashMap + Heap | O(n log k) | O(n) | Good balance |
| Bucket Sort | O(n) | O(n) | Optimal |
| Sort | O(n log n) | O(n) | Simplest code |

---

## 3. Subarray Sum Equals K

**Problem:** Given an integer array and an integer `k`, return the total number of subarrays whose sum equals `k`.

**Example:**
```
Input:  nums = [1,1,1], k = 2
Output: 2  → subarrays [1,1] at index [0,1] and [1,2]
```

---

### Approach 1: Brute Force

```python
def subarraySum(nums: list[int], k: int) -> int:
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total == k:
                count += 1
    return count
```

- **Time:** O(n²)
- **Space:** O(1)

---

### Approach 2: Prefix Sum + HashMap ✅ Optimal

**Intuition:** If `prefix[j] - prefix[i] == k`, then subarray `[i+1..j]` sums to k.
Equivalently, `prefix[i] == prefix[j] - k`.

Keep a running prefix sum and a HashMap counting how many times each prefix sum has appeared. For each new prefix sum, check if `(prefix_sum - k)` exists in the map.

```python
from collections import defaultdict

def subarraySum(nums: list[int], k: int) -> int:
    prefix_count = defaultdict(int)
    prefix_count[0] = 1   # empty subarray has sum 0
    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num
        count += prefix_count[prefix_sum - k]
        prefix_count[prefix_sum] += 1

    return count
```

**Walkthrough:**
```
nums = [1,1,1], k=2
prefix_count = {0:1}, prefix_sum=0, count=0

num=1: prefix_sum=1, look for 1-2=-1 → 0 times, count=0, map={0:1,1:1}
num=1: prefix_sum=2, look for 2-2=0  → 1 time,  count=1, map={0:1,1:1,2:1}
num=1: prefix_sum=3, look for 3-2=1  → 1 time,  count=2, map={0:1,1:1,2:1,3:1}

Result: 2 ✅
```

- **Time:** O(n)
- **Space:** O(n)

> **Key insight:** Initializing `prefix_count[0] = 1` handles subarrays that start at index 0.

---

## 4. Longest Substring Without Repeating Characters

**Problem:** Find the length of the longest substring without repeating characters.

**Example:**
```
Input:  "abcabcbb"
Output: 3  → "abc"

Input:  "pwwkew"
Output: 3  → "wke"
```

---

### Approach 1: Brute Force

```python
def lengthOfLongestSubstring(s: str) -> int:
    max_len = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            max_len = max(max_len, j - i + 1)
    return max_len
```

- **Time:** O(n²)
- **Space:** O(min(n, m)) — m = charset size

---

### Approach 2: Sliding Window + HashSet

**Intuition:** Use two pointers. Expand right. When a duplicate is found, shrink from the left until the duplicate is removed.

```python
def lengthOfLongestSubstring(s: str) -> int:
    seen = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len
```

- **Time:** O(n)
- **Space:** O(min(n, m))

---

### Approach 3: Sliding Window + HashMap (Jump) ✅ Optimal

**Intuition:** Store the last seen index of each character. When a repeat is found, jump `left` directly to `last_seen[char] + 1` — skipping character-by-character removal.

```python
def lengthOfLongestSubstring(s: str) -> int:
    last_seen = {}
    left = 0
    max_len = 0

    for right, char in enumerate(s):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1   # jump past the duplicate
        last_seen[char] = right
        max_len = max(max_len, right - left + 1)

    return max_len
```

**Walkthrough:**
```
s = "abcabcbb"

right=0 (a): left=0, map={a:0}, len=1
right=1 (b): left=0, map={a:0,b:1}, len=2
right=2 (c): left=0, map={a:0,b:1,c:2}, len=3
right=3 (a): a at 0 >= left(0) → left=1, map={a:3}, len=3
right=4 (b): b at 1 >= left(1) → left=2, map={b:4}, len=3
right=5 (c): c at 2 >= left(2) → left=3, map={c:5}, len=3
right=6 (b): b at 4 >= left(3) → left=5, map={b:6}, len=2
right=7 (b): b at 6 >= left(5) → left=7, map={b:7}, len=1

Max = 3 ✅
```

- **Time:** O(n) — each character visited at most twice
- **Space:** O(min(n, m))

---

## 5. 4Sum II

**Problem:** Given four integer arrays A, B, C, D of length n, return the number of tuples (i,j,k,l) such that `A[i] + B[j] + C[k] + D[l] == 0`.

**Example:**
```
Input:  A=[1,2], B=[-2,-1], C=[-1,2], D=[0,2]
Output: 2
```

---

### Approach 1: Brute Force — O(n⁴)

Check all combinations. Not feasible for large n.

---

### Approach 2: Split into Two Halves + HashMap ✅ Optimal

**Intuition:** Divide the problem into two halves: (A+B) and (C+D). Store all pairwise sums of A+B in a HashMap. For each pair in C+D, check if `-(C[k]+D[l])` exists in the map.

```python
from collections import defaultdict

def fourSumCount(A, B, C, D) -> int:
    ab_sum = defaultdict(int)

    for a in A:
        for b in B:
            ab_sum[a + b] += 1

    count = 0
    for c in C:
        for d in D:
            count += ab_sum[-(c + d)]

    return count
```

**Walkthrough:**
```
A=[1,2], B=[-2,-1]
AB sums: 1+(-2)=-1, 1+(-1)=0, 2+(-2)=0, 2+(-1)=1
ab_sum = {-1:1, 0:2, 1:1}

C=[-1,2], D=[0,2]
CD pairs:
  -1+0=-1 → look for 1  → ab_sum[1]=1,  count=1
  -1+2= 1 → look for -1 → ab_sum[-1]=1, count=2
   2+0= 2 → look for -2 → ab_sum[-2]=0, count=2
   2+2= 4 → look for -4 → ab_sum[-4]=0, count=2

Result: 2 ✅
```

- **Time:** O(n²) — two passes of n²
- **Space:** O(n²) — HashMap stores up to n² sums

---

## 6. Continuous Subarray Sum

**Problem:** Given an integer array and an integer `k`, return `true` if there exists a subarray of length ≥ 2 whose sum is a multiple of `k`.

**Example:**
```
Input:  nums = [23,2,4,6,7], k = 6
Output: true  → [2,4] sums to 6

Input:  nums = [23,2,6,4,7], k = 6
Output: true  → [23,2,6,4,7] sums to 42
```

---

### Core Insight: Modular Arithmetic

If `prefix[j] % k == prefix[i] % k`, then `(prefix[j] - prefix[i]) % k == 0`, meaning subarray `[i+1..j]` is a multiple of k.

So track the **first index** where each remainder appears. If the same remainder appears again at a distance ≥ 2, return true.

---

### Approach 1: Prefix Sum + HashMap ✅ Optimal

```python
def checkSubarraySum(nums: list[int], k: int) -> bool:
    # remainder → earliest index where this remainder was seen
    remainder_index = {0: -1}  # empty prefix at index -1
    prefix_sum = 0

    for i, num in enumerate(nums):
        prefix_sum += num
        remainder = prefix_sum % k

        if remainder in remainder_index:
            if i - remainder_index[remainder] >= 2:
                return True
        else:
            remainder_index[remainder] = i  # only store first occurrence

    return False
```

**Walkthrough:**
```
nums = [23,2,4,6,7], k=6
remainder_index = {0:-1}

i=0: sum=23, rem=23%6=5  → not seen → {0:-1, 5:0}
i=1: sum=25, rem=25%6=1  → not seen → {0:-1, 5:0, 1:1}
i=2: sum=29, rem=29%6=5  → seen at 0 → gap=2-0=2 >= 2 → True ✅
```

- **Time:** O(n)
- **Space:** O(min(n, k)) — at most k distinct remainders

> **Why store only the FIRST occurrence?** We want the longest possible subarray, so storing the earliest index maximizes the gap.

---

### Approach 2: Brute Force

```python
def checkSubarraySum(nums: list[int], k: int) -> bool:
    for i in range(len(nums)):
        total = nums[i]
        for j in range(i + 1, len(nums)):
            total += nums[j]
            if total % k == 0:
                return True
    return False
```

- **Time:** O(n²)
- **Space:** O(1)

---

## 7. Count Number of Nice Subarrays

**Problem:** Given an array of integers and an integer `k`, return the number of nice subarrays — subarrays containing exactly `k` odd numbers.

**Example:**
```
Input:  nums = [1,1,2,1,1], k = 3
Output: 2  → [1,1,2,1] and [1,2,1,1]
```

---

### Core Insight

Convert: replace odd numbers with 1, even with 0. Now "subarrays with exactly k odd numbers" = "subarrays with sum exactly k". This reduces to the **Subarray Sum Equals K** pattern.

---

### Approach 1: Prefix Sum + HashMap ✅

```python
from collections import defaultdict

def numberOfSubarrays(nums: list[int], k: int) -> int:
    prefix_count = defaultdict(int)
    prefix_count[0] = 1
    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num % 2   # 1 if odd, 0 if even
        count += prefix_count[prefix_sum - k]
        prefix_count[prefix_sum] += 1

    return count
```

**Walkthrough:**
```
nums = [1,1,2,1,1], k=3
(converted):  [1,1,0,1,1]

prefix_count={0:1}, sum=0, count=0

num=1: sum=1, look for -2 → 0, count=0, {0:1,1:1}
num=1: sum=2, look for -1 → 0, count=0, {0:1,1:1,2:1}
num=2: sum=2, look for -1 → 0, count=0, {0:1,1:1,2:2}
num=1: sum=3, look for 0  → 1, count=1, {0:1,1:1,2:2,3:1}
num=1: sum=4, look for 1  → 1, count=2, {0:1,1:1,2:2,3:1,4:1}

Result: 2 ✅
```

- **Time:** O(n)
- **Space:** O(n)

---

### Approach 2: Sliding Window — At Most K Trick

**Intuition:** `exactly(k) = atMost(k) - atMost(k-1)`

```python
def numberOfSubarrays(nums: list[int], k: int) -> int:
    def atMost(k):
        left = odd_count = result = 0
        for right in range(len(nums)):
            if nums[right] % 2 == 1:
                odd_count += 1
            while odd_count > k:
                if nums[left] % 2 == 1:
                    odd_count -= 1
                left += 1
            result += right - left + 1
        return result

    return atMost(k) - atMost(k - 1)
```

- **Time:** O(n)
- **Space:** O(1)

---

---

## 🔹 Transaction / Analytics Style

---

## 8. Frequency of the Most Frequent Element

**Problem:** You can increment any element by 1. Given integer `k` (max total increments), find the maximum frequency any element can have.

**Example:**
```
Input:  nums = [1,2,4], k = 5
Output: 3  → increment 1→4 (costs 3) and 2→4 (costs 2), total 5
```

---

### Approach 1: Sort + Sliding Window ✅ Optimal

**Intuition:** Sort the array. For a window `[left..right]`, to make all elements equal to `nums[right]` (the largest), we need:
```
nums[right] * window_size - window_sum <= k
```

If cost exceeds k, shrink from the left.

```python
def maxFrequency(nums: list[int], k: int) -> int:
    nums.sort()
    left = 0
    window_sum = 0
    max_freq = 1

    for right in range(len(nums)):
        window_sum += nums[right]
        # cost to make all elements == nums[right]
        while nums[right] * (right - left + 1) - window_sum > k:
            window_sum -= nums[left]
            left += 1
        max_freq = max(max_freq, right - left + 1)

    return max_freq
```

**Walkthrough:**
```
nums = [1,2,4], k=5 → sorted: [1,2,4]

right=0: sum=1, cost=1*1-1=0<=5, freq=1
right=1: sum=3, cost=2*2-3=1<=5, freq=2
right=2: sum=7, cost=4*3-7=5<=5, freq=3 ✅
```

- **Time:** O(n log n) — sort dominates
- **Space:** O(1)

---

### Approach 2: Sort + HashMap of Prefix Sums

```python
from collections import defaultdict

def maxFrequency(nums: list[int], k: int) -> int:
    nums.sort()
    prefix = [0] * (len(nums) + 1)
    for i, num in enumerate(nums):
        prefix[i + 1] = prefix[i] + num

    max_freq = 1
    for right in range(1, len(nums)):
        # binary search for the leftmost valid left
        lo, hi = 0, right
        while lo < hi:
            mid = (lo + hi) // 2
            window_size = right - mid + 1
            window_sum = prefix[right + 1] - prefix[mid]
            if nums[right] * window_size - window_sum <= k:
                hi = mid
            else:
                lo = mid + 1
        max_freq = max(max_freq, right - lo + 1)

    return max_freq
```

- **Time:** O(n log n)
- **Space:** O(n)

---

## 9. Longest Consecutive Sequence

**Problem:** Given an unsorted array, find the length of the longest consecutive elements sequence. Must run in O(n).

**Example:**
```
Input:  [100,4,200,1,3,2]
Output: 4  → [1,2,3,4]
```

---

### Approach 1: Sort

```python
def longestConsecutive(nums: list[int]) -> int:
    if not nums:
        return 0
    nums = sorted(set(nums))
    best = current = 1

    for i in range(1, len(nums)):
        if nums[i] == nums[i-1] + 1:
            current += 1
            best = max(best, current)
        else:
            current = 1

    return best
```

- **Time:** O(n log n) — ❌ doesn't meet O(n) requirement

---

### Approach 2: HashSet — Only Start Sequences ✅ Optimal

**Intuition:** Put all numbers in a set. For each number, only start counting a sequence if `num - 1` is NOT in the set (meaning it's the start of a sequence). Then count forward.

```python
def longestConsecutive(nums: list[int]) -> int:
    num_set = set(nums)
    best = 0

    for num in num_set:
        if num - 1 not in num_set:   # start of a sequence
            current = num
            length = 1

            while current + 1 in num_set:
                current += 1
                length += 1

            best = max(best, length)

    return best
```

**Walkthrough:**
```
nums = [100,4,200,1,3,2]
set  = {1,2,3,4,100,200}

num=1: 0 not in set → start! 1→2→3→4 → length=4
num=2: 1 in set → skip
num=3: 2 in set → skip
num=4: 3 in set → skip
num=100: 99 not in set → start! just 100 → length=1
num=200: 199 not in set → start! just 200 → length=1

Best = 4 ✅
```

- **Time:** O(n) — each number is visited at most twice (outer + inner loop combined)
- **Space:** O(n)

---

### Approach 3: HashMap with Sequence Boundaries

```python
def longestConsecutive(nums: list[int]) -> int:
    length_map = {}  # num → length of sequence it belongs to
    best = 0

    for num in nums:
        if num not in length_map:
            left = length_map.get(num - 1, 0)
            right = length_map.get(num + 1, 0)
            total = left + right + 1

            length_map[num] = total
            length_map[num - left] = total   # update left boundary
            length_map[num + right] = total  # update right boundary

            best = max(best, total)

    return best
```

- **Time:** O(n)
- **Space:** O(n)

---

## 10. Find All Anagrams in a String

**Problem:** Given strings `s` and `p`, return all start indices in `s` where an anagram of `p` begins.

**Example:**
```
Input:  s = "cbaebabacd", p = "abc"
Output: [0, 6]
```

---

### Approach 1: Fixed Sliding Window + HashMap ✅

**Intuition:** Slide a window of size `len(p)` over `s`. At each position, compare character frequencies. Use two frequency maps and a `matches` counter to avoid re-comparing all 26 characters on every step.

```python
from collections import Counter

def findAnagrams(s: str, p: str) -> list[int]:
    if len(p) > len(s):
        return []

    p_count = Counter(p)
    window = Counter(s[:len(p)])
    result = []

    # Number of characters with matching frequency
    matches = sum(1 for c in p_count if p_count[c] == window[c])

    if matches == len(p_count):
        result.append(0)

    for i in range(len(p), len(s)):
        # Add new character on the right
        new_char = s[i]
        old_char = s[i - len(p)]

        # Update matches for new character
        if new_char in p_count:
            if window[new_char] == p_count[new_char]:
                matches -= 1
            window[new_char] += 1
            if window[new_char] == p_count[new_char]:
                matches += 1

        # Update matches for removed character
        if old_char in p_count:
            if window[old_char] == p_count[old_char]:
                matches -= 1
            window[old_char] -= 1
            if window[old_char] == p_count[old_char]:
                matches += 1

        if matches == len(p_count):
            result.append(i - len(p) + 1)

    return result
```

- **Time:** O(n) — each character processed once
- **Space:** O(1) — at most 26 keys in frequency maps

---

### Approach 2: Sliding Window + Sort Comparison

```python
def findAnagrams(s: str, p: str) -> list[int]:
    p_sorted = sorted(p)
    result = []
    k = len(p)

    for i in range(len(s) - k + 1):
        if sorted(s[i:i+k]) == p_sorted:
            result.append(i)

    return result
```

- **Time:** O((n - k) · k log k) — sorting each window
- **Space:** O(k)

---

## 11. Minimum Window Substring

**Problem:** Given strings `s` and `t`, return the minimum window in `s` that contains all characters of `t`. Return "" if none exists.

**Example:**
```
Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
```

---

### Approach 1: Sliding Window + Two HashMaps ✅ Optimal

**Intuition:** Expand the right pointer to include characters. Once all characters of `t` are covered, shrink from the left to minimize the window. Track with a `formed` counter (characters that meet their required frequency).

```python
from collections import Counter

def minWindow(s: str, t: str) -> str:
    if not t or not s:
        return ""

    t_count = Counter(t)
    required = len(t_count)      # unique chars needed
    formed = 0                   # unique chars currently satisfied
    window = {}

    left = 0
    min_len = float("inf")
    result = ""

    for right in range(len(s)):
        char = s[right]
        window[char] = window.get(char, 0) + 1

        if char in t_count and window[char] == t_count[char]:
            formed += 1

        while formed == required:
            # Update result
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = s[left:right + 1]

            # Shrink from left
            left_char = s[left]
            window[left_char] -= 1
            if left_char in t_count and window[left_char] < t_count[left_char]:
                formed -= 1
            left += 1

    return result
```

**Walkthrough:**
```
s = "ADOBECODEBANC", t = "ABC"
t_count = {A:1, B:1, C:1}, required = 3

Expand right until all 3 covered → window "ADOBEC" (0..5)
Shrink: remove A → not valid
Continue expanding, find "DOBECODEBA" → shrink
Eventually find "BANC" (9..12), length 4 ✅
```

- **Time:** O(n + m) — n = len(s), m = len(t)
- **Space:** O(m) — t_count plus window characters

---

### Approach 2: Filtered String Optimization

**Intuition:** If `t` is very small but `s` is huge, many characters in `s` are irrelevant. Pre-filter `s` to only keep characters that appear in `t`.

```python
def minWindow(s: str, t: str) -> str:
    from collections import Counter
    t_count = Counter(t)
    required = len(t_count)

    # Filter s: keep only chars in t
    filtered = [(i, c) for i, c in enumerate(s) if c in t_count]

    window = {}
    formed = 0
    left = 0
    result = ""
    min_len = float("inf")

    for right in range(len(filtered)):
        char = filtered[right][1]
        window[char] = window.get(char, 0) + 1
        if window[char] == t_count[char]:
            formed += 1

        while formed == required:
            start = filtered[left][0]
            end = filtered[right][0]
            if end - start + 1 < min_len:
                min_len = end - start + 1
                result = s[start:end + 1]
            left_char = filtered[left][1]
            window[left_char] -= 1
            if window[left_char] < t_count[left_char]:
                formed -= 1
            left += 1

    return result
```

- **Time:** O(n + m) but faster in practice when `|t| << |s|`
- **Space:** O(n + m)

---

## 12. Number of Subarrays with Sum K

> This is identical to **Problem 3: Subarray Sum Equals K**. The same prefix sum + HashMap approach applies.

```python
from collections import defaultdict

def numSubarraysWithSum(nums: list[int], goal: int) -> int:
    prefix_count = defaultdict(int)
    prefix_count[0] = 1
    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num
        count += prefix_count[prefix_sum - goal]
        prefix_count[prefix_sum] += 1

    return count
```

**Alternative — Sliding Window (works because values are 0 or 1):**

```python
def numSubarraysWithSum(nums: list[int], goal: int) -> int:
    def atMost(k):
        if k < 0:
            return 0
        left = total = result = 0
        for right in range(len(nums)):
            total += nums[right]
            while total > k:
                total -= nums[left]
                left += 1
            result += right - left + 1
        return result

    return atMost(goal) - atMost(goal - 1)
```

- **Time:** O(n)
- **Space:** O(n) for prefix sum, O(1) for sliding window

---

---

## 🔹 Advanced HashMap Usage

---

## 13. Time Based Key-Value Store

**Problem:** Design a data structure that stores key-value pairs with timestamps and supports:
- `set(key, value, timestamp)` — store the value at the given timestamp
- `get(key, timestamp)` — return the value at the largest timestamp ≤ given timestamp

**Example:**
```
set("foo", "bar", 1)
get("foo", 1)  → "bar"
get("foo", 3)  → "bar"  (largest ts ≤ 3 is 1)
set("foo", "bar2", 4)
get("foo", 4)  → "bar2"
get("foo", 5)  → "bar2"
```

---

### Approach 1: HashMap + Binary Search ✅ Optimal

**Intuition:** Store a list of `(timestamp, value)` pairs per key. Since timestamps are strictly increasing (per problem guarantee), the list is always sorted. Use binary search for O(log n) get queries.

```python
import bisect
from collections import defaultdict

class TimeMap:
    def __init__(self):
        self.store = defaultdict(list)  # key → [(timestamp, value)]

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        entries = self.store[key]  # sorted by timestamp

        # Binary search: find rightmost ts <= timestamp
        lo, hi = 0, len(entries) - 1
        result = ""

        while lo <= hi:
            mid = (lo + hi) // 2
            if entries[mid][0] <= timestamp:
                result = entries[mid][1]  # candidate answer
                lo = mid + 1             # try to find a later one
            else:
                hi = mid - 1

        return result
```

**Using bisect:**
```python
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        entries = self.store[key]
        # bisect_right on timestamps
        timestamps = [e[0] for e in entries]
        idx = bisect.bisect_right(timestamps, timestamp) - 1
        return entries[idx][1] if idx >= 0 else ""
```

- **Time:** `set` O(1), `get` O(log n)
- **Space:** O(n) total — n = number of set operations

---

### Approach 2: Sorted Dict (SortedContainers)

```python
from sortedcontainers import SortedDict
from collections import defaultdict

class TimeMap:
    def __init__(self):
        self.store = defaultdict(SortedDict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        sd = self.store[key]
        idx = sd.bisect_right(timestamp) - 1
        if idx < 0:
            return ""
        return sd.peekitem(idx)[1]
```

- **Time:** `set` O(log n), `get` O(log n)
- **Space:** O(n)

---

## 14. Design Underground System

**Problem:** Design a system that:
- `checkIn(id, stationName, t)` — customer checks in
- `checkOut(id, stationName, t)` — customer checks out
- `getAverageTime(startStation, endStation)` — return average travel time

**Example:**
```
checkIn(45, "Leyton", 3)
checkIn(32, "Paradise", 8)
checkOut(45, "Waterloo", 15)
checkOut(32, "Cambridge", 22)
getAverageTime("Leyton", "Waterloo")    → 12.0
getAverageTime("Paradise", "Cambridge") → 14.0
```

---

### Approach: Two HashMaps ✅

**Intuition:**
- `check_ins`: `id → (station, time)` — track where/when each person checked in
- `travel_data`: `(start, end) → (total_time, trip_count)` — accumulate journey stats

```python
class UndergroundSystem:

    def __init__(self):
        self.check_ins = {}       # id → (station, time)
        self.travel_data = {}     # (start, end) → (total_time, count)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_time = self.check_ins.pop(id)
        route = (start_station, stationName)
        total, count = self.travel_data.get(route, (0, 0))
        self.travel_data[route] = (total + (t - start_time), count + 1)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.travel_data[(startStation, endStation)]
        return total / count
```

**Walkthrough:**
```
checkIn(45, "Leyton", 3)
  → check_ins = {45: ("Leyton", 3)}

checkOut(45, "Waterloo", 15)
  → duration = 15 - 3 = 12
  → travel_data = {("Leyton","Waterloo"): (12, 1)}
  → check_ins = {}   (popped)

checkIn(45, "Leyton", 10)
checkOut(45, "Waterloo", 20)
  → duration = 10
  → travel_data = {("Leyton","Waterloo"): (22, 2)}

getAverageTime("Leyton","Waterloo") → 22/2 = 11.0 ✅
```

- **Time:** All operations O(1)
- **Space:** O(P + R) — P = concurrent passengers, R = unique routes

---

## 15. Insert Delete GetRandom O(1)

**Problem:** Design a data structure supporting:
- `insert(val)` — insert val if not present, return true/false
- `remove(val)` — remove val if present, return true/false
- `getRandom()` — return a random element with equal probability

All operations must be O(1) average time.

---

### Core Challenge

- HashMap gives O(1) insert/remove/lookup
- But random access requires an array (index-based)
- The trick: maintain **both** a list and a HashMap together

---

### Approach: HashMap + List ✅

**Key Trick for O(1) Remove:** When removing an element, swap it with the last element in the list, update the map, then pop from the end. This avoids the O(n) cost of mid-list deletion.

```python
import random

class RandomizedSet:

    def __init__(self):
        self.val_to_idx = {}   # value → index in list
        self.vals = []         # list of values

    def insert(self, val: int) -> bool:
        if val in self.val_to_idx:
            return False
        self.vals.append(val)
        self.val_to_idx[val] = len(self.vals) - 1
        return True

    def remove(self, val: int) -> bool:
        if val not in self.val_to_idx:
            return False

        # Swap val with the last element
        idx = self.val_to_idx[val]
        last = self.vals[-1]

        self.vals[idx] = last
        self.val_to_idx[last] = idx   # update last element's index

        # Remove the last element
        self.vals.pop()
        del self.val_to_idx[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.vals)
```

**Walkthrough:**
```
insert(1): vals=[1], map={1:0}
insert(2): vals=[1,2], map={1:0, 2:1}
insert(3): vals=[1,2,3], map={1:0, 2:1, 3:2}

remove(1):
  idx of 1 = 0
  last = 3 (vals[-1])
  swap: vals=[3,2,3] → vals[0]=3 → vals=[3,2,3]
  update map: map[3]=0
  pop: vals=[3,2], del map[1]
  map={3:0, 2:1}  ✅

getRandom(): random.choice([3,2])
```

- **Time:** All operations O(1) average
- **Space:** O(n)

---

---

## Summary Table

| # | Problem | Best Approach | Time | Space |
|---|---------|--------------|------|-------|
| 1 | Group Anagrams | Freq array as key | O(n·k) | O(n·k) |
| 2 | Top K Frequent Elements | Bucket Sort | O(n) | O(n) |
| 3 | Subarray Sum Equals K | Prefix Sum + HashMap | O(n) | O(n) |
| 4 | Longest Substring No Repeat | Sliding Window + HashMap (jump) | O(n) | O(m) |
| 5 | 4Sum II | Split halves + HashMap | O(n²) | O(n²) |
| 6 | Continuous Subarray Sum | Prefix Remainder + HashMap | O(n) | O(k) |
| 7 | Count Nice Subarrays | Prefix Sum + HashMap | O(n) | O(n) |
| 8 | Freq of Most Frequent Element | Sort + Sliding Window | O(n log n) | O(1) |
| 9 | Longest Consecutive Sequence | HashSet (start only) | O(n) | O(n) |
| 10 | Find All Anagrams | Sliding Window + match counter | O(n) | O(1) |
| 11 | Minimum Window Substring | Sliding Window + formed counter | O(n+m) | O(m) |
| 12 | Subarrays with Sum K | Prefix Sum + HashMap | O(n) | O(n) |
| 13 | Time Based Key-Value Store | HashMap + Binary Search | get O(log n) | O(n) |
| 14 | Design Underground System | Two HashMaps | O(1) all | O(P+R) |
| 15 | Insert Delete GetRandom | HashMap + List (swap trick) | O(1) all | O(n) |

---

## Key Patterns Reference

| Pattern | Problems | Core Idea |
|---------|----------|-----------|
| **Prefix Sum + HashMap** | 3, 7, 12 | `count[prefix - k]` gives subarrays summing to k |
| **Prefix Remainder** | 6 | Same remainder → divisible difference |
| **Sliding Window + HashMap** | 4, 10, 11 | Expand right, shrink left, track state |
| **Bucket Sort** | 2 | Frequency as array index → O(n) top-k |
| **HashMap as canonical key** | 1, 10 | Sorted/freq tuple fingerprints anagram groups |
| **Split & conquer** | 5 | Reduce O(n⁴) to O(n²) by halving |
| **HashSet sequence start** | 9 | Only start sequence at `num-1 ∉ set` |
| **Swap-to-end delete** | 15 | O(1) removal from list by swapping with tail |
| **Two maps: active + aggregate** | 14 | Separate in-flight data from completed records |
| **Sorted list + binary search** | 13 | Timestamps always increasing → binary search |

---

## Prefix Sum + HashMap Deep Dive

This pattern solves a whole family of subarray problems:

```
# Generic template:
prefix_count = {0: 1}
prefix_sum = 0
result = 0

for num in nums:
    prefix_sum += transform(num)   # e.g., num%2, num, 1 if odd else 0
    result += prefix_count[prefix_sum - target]
    prefix_count[prefix_sum] += 1
```

| Problem | transform(num) | target |
|---------|---------------|--------|
| Subarray Sum = K | `num` | `k` |
| Count Nice Subarrays | `num % 2` | `k` |
| Continuous Subarray Sum | `sum % k` stored as remainder | same remainder |
| Binary subarrays with sum | `num` (0 or 1) | `goal` |
