# HashMap LeetCode Problems — Python Solutions & Explanations

> A comprehensive guide to 10 classic HashMap problems, covering multiple approaches, time/space complexities, and intuition behind each solution.

---

## Table of Contents

1. [Two Sum](#1-two-sum)
2. [Contains Duplicate](#2-contains-duplicate)
3. [Contains Duplicate II](#3-contains-duplicate-ii)
4. [Valid Anagram](#4-valid-anagram)
5. [Intersection of Two Arrays](#5-intersection-of-two-arrays)
6. [Intersection of Two Arrays II](#6-intersection-of-two-arrays-ii)
7. [First Unique Character in a String](#7-first-unique-character-in-a-string)
8. [Majority Element](#8-majority-element)
9. [Isomorphic Strings](#9-isomorphic-strings)
10. [Word Pattern](#10-word-pattern)

---

## 1. Two Sum

**Problem:** Given an array of integers `nums` and a target integer, return the indices of the two numbers that add up to the target.

---

### Approach 1: Brute Force *(O(n²) time)*

Check every pair of elements.

```python
def twoSum(nums: list[int], target: int) -> list[int]:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
```

- **Time:** O(n²)
- **Space:** O(1)
- **Drawback:** Too slow for large inputs.

---

### Approach 2: HashMap (One-pass) ✅ Optimal

**Intuition:** For each number `x`, we need `target - x`. Store each number's index in a map as we go. Before inserting, check if the complement already exists.

```python
def twoSum(nums: list[int], target: int) -> list[int]:
    seen = {}  # value -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []
```

**Walkthrough:**
```
nums = [2, 7, 11, 15], target = 9

i=0: num=2, complement=7 → not in seen → seen={2:0}
i=1: num=7, complement=2 → found in seen! → return [0, 1]
```

- **Time:** O(n) — single pass
- **Space:** O(n) — HashMap stores up to n elements

---

### Approach 3: Two Pointers (Sorted) — *(returns values, not original indices)*

```python
def twoSum_sorted(nums: list[int], target: int) -> list[int]:
    sorted_nums = sorted(enumerate(nums), key=lambda x: x[1])
    left, right = 0, len(sorted_nums) - 1

    while left < right:
        total = sorted_nums[left][1] + sorted_nums[right][1]
        if total == target:
            return [sorted_nums[left][0], sorted_nums[right][0]]
        elif total < target:
            left += 1
        else:
            right -= 1

    return []
```

- **Time:** O(n log n) — due to sorting
- **Space:** O(n)
- **Note:** Works but HashMap approach is simpler and faster.

---

## 2. Contains Duplicate

**Problem:** Return `true` if any value appears at least twice in the array.

---

### Approach 1: Sorting

```python
def containsDuplicate(nums: list[int]) -> bool:
    nums.sort()
    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            return True
    return False
```

- **Time:** O(n log n)
- **Space:** O(1) or O(n) depending on sort implementation

---

### Approach 2: HashSet ✅ Optimal

**Intuition:** Use a set to track seen elements. If an element is already in the set, it's a duplicate.

```python
def containsDuplicate(nums: list[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
```

**One-liner:**
```python
def containsDuplicate(nums: list[int]) -> bool:
    return len(nums) != len(set(nums))
```

- **Time:** O(n)
- **Space:** O(n)

---

## 3. Contains Duplicate II

**Problem:** Return `true` if there exist two indices `i` and `j` such that `nums[i] == nums[j]` and `abs(i - j) <= k`.

---

### Approach 1: HashMap ✅

**Intuition:** Store the most recent index of each number. When we see a repeat, check if the index gap is within `k`.

```python
def containsNearbyDuplicate(nums: list[int], k: int) -> bool:
    index_map = {}  # value -> last seen index

    for i, num in enumerate(nums):
        if num in index_map and i - index_map[num] <= k:
            return True
        index_map[num] = i  # always update to the most recent index

    return False
```

**Walkthrough:**
```
nums = [1, 2, 3, 1], k = 3

i=0: num=1 → not seen → {1:0}
i=1: num=2 → not seen → {1:0, 2:1}
i=2: num=3 → not seen → {1:0, 2:1, 3:2}
i=3: num=1 → seen at 0, gap = 3-0 = 3 <= 3 → True ✅
```

- **Time:** O(n)
- **Space:** O(min(n, k)) — at most k+1 entries stored

---

### Approach 2: Sliding Window with Set

**Intuition:** Maintain a sliding window of size `k`. Use a set to check for duplicates within the window.

```python
def containsNearbyDuplicate(nums: list[int], k: int) -> bool:
    window = set()

    for i, num in enumerate(nums):
        if num in window:
            return True
        window.add(num)
        if len(window) > k:
            window.remove(nums[i - k])  # shrink window from the left

    return False
```

- **Time:** O(n)
- **Space:** O(k) — tighter memory bound

---

## 4. Valid Anagram

**Problem:** Given strings `s` and `t`, return `true` if `t` is an anagram of `s`.

---

### Approach 1: Sorting

```python
def isAnagram(s: str, t: str) -> bool:
    return sorted(s) == sorted(t)
```

- **Time:** O(n log n)
- **Space:** O(n)

---

### Approach 2: HashMap (Frequency Count) ✅ Optimal

**Intuition:** Count character frequencies in both strings. If all counts match, they are anagrams.

```python
def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    count = {}

    for c in s:
        count[c] = count.get(c, 0) + 1
    for c in t:
        count[c] = count.get(c, 0) - 1

    return all(v == 0 for v in count.values())
```

**Using `collections.Counter`:**
```python
from collections import Counter

def isAnagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)
```

- **Time:** O(n)
- **Space:** O(1) — at most 26 keys for lowercase letters (O(k) for unicode)

---

### Approach 3: Fixed Array (Lowercase only)

```python
def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    freq = [0] * 26
    for c in s:
        freq[ord(c) - ord('a')] += 1
    for c in t:
        freq[ord(c) - ord('a')] -= 1

    return all(f == 0 for f in freq)
```

- **Time:** O(n)
- **Space:** O(1) — fixed size array of 26

---

## 5. Intersection of Two Arrays

**Problem:** Return an array of unique elements that appear in both arrays.

---

### Approach 1: Two Sets ✅ Optimal

**Intuition:** Convert both arrays to sets. The intersection of two sets gives elements present in both.

```python
def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    set1 = set(nums1)
    set2 = set(nums2)
    return list(set1 & set2)
```

**Alternative using built-in:**
```python
def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    return list(set(nums1).intersection(set(nums2)))
```

- **Time:** O(n + m) — building sets + intersection
- **Space:** O(n + m)

---

### Approach 2: HashMap + Set

```python
def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    seen = set(nums1)
    result = set()

    for num in nums2:
        if num in seen:
            result.add(num)

    return list(result)
```

- **Time:** O(n + m)
- **Space:** O(n)

---

### Approach 3: Binary Search (Sorted Arrays)

```python
import bisect

def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    nums1.sort()
    result = set()

    for num in nums2:
        idx = bisect.bisect_left(nums1, num)
        if idx < len(nums1) and nums1[idx] == num:
            result.add(num)

    return list(result)
```

- **Time:** O((n + m) log n)
- **Space:** O(1) extra (excluding result)

---

## 6. Intersection of Two Arrays II

**Problem:** Return all elements that appear in both arrays (with duplicates, based on frequency).

---

### Approach 1: HashMap (Frequency Count) ✅ Optimal

**Intuition:** Count occurrences in one array using a map. For the second array, decrement the count whenever a match is found and collect it in the result.

```python
from collections import Counter

def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    count = Counter(nums1)
    result = []

    for num in nums2:
        if count.get(num, 0) > 0:
            result.append(num)
            count[num] -= 1

    return result
```

**Walkthrough:**
```
nums1 = [1,2,2,1], nums2 = [2,2]

count = {1:2, 2:2}

num=2: count[2]=2>0 → result=[2], count={1:2, 2:1}
num=2: count[2]=1>0 → result=[2,2], count={1:2, 2:0}

Output: [2, 2] ✅
```

- **Time:** O(n + m)
- **Space:** O(min(n, m)) — count the smaller array

---

### Approach 2: Sorting + Two Pointers

**Intuition:** Sort both arrays. Use two pointers to walk through them together and collect matching elements.

```python
def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    nums1.sort()
    nums2.sort()
    i, j = 0, 0
    result = []

    while i < len(nums1) and j < len(nums2):
        if nums1[i] == nums2[j]:
            result.append(nums1[i])
            i += 1
            j += 1
        elif nums1[i] < nums2[j]:
            i += 1
        else:
            j += 1

    return result
```

- **Time:** O(n log n + m log m)
- **Space:** O(1) extra

> **Follow-up Interview Note:** If one array is much larger and stored on disk, load the smaller array into a HashMap and stream through the larger one. The HashMap approach is better in this case.

---

## 7. First Unique Character in a String

**Problem:** Return the index of the first non-repeating character. Return `-1` if none exists.

---

### Approach 1: HashMap (Two-pass) ✅

**Intuition:** First pass — count frequency of each character. Second pass — return the index of the first character with frequency 1.

```python
def firstUniqChar(s: str) -> int:
    count = {}

    for c in s:
        count[c] = count.get(c, 0) + 1

    for i, c in enumerate(s):
        if count[c] == 1:
            return i

    return -1
```

**Using Counter:**
```python
from collections import Counter

def firstUniqChar(s: str) -> int:
    count = Counter(s)
    for i, c in enumerate(s):
        if count[c] == 1:
            return i
    return -1
```

- **Time:** O(n)
- **Space:** O(1) — at most 26 keys

---

### Approach 2: Fixed Array (Lowercase Only)

```python
def firstUniqChar(s: str) -> int:
    freq = [0] * 26

    for c in s:
        freq[ord(c) - ord('a')] += 1

    for i, c in enumerate(s):
        if freq[ord(c) - ord('a')] == 1:
            return i

    return -1
```

- **Time:** O(n)
- **Space:** O(1)

---

### Approach 3: Using `str.index()` and `str.rindex()`

**Intuition:** A character is unique if its first and last occurrence are the same index.

```python
def firstUniqChar(s: str) -> int:
    unique_indices = [
        i for i, c in enumerate(s)
        if s.index(c) == s.rindex(c)
    ]
    return unique_indices[0] if unique_indices else -1
```

- **Time:** O(n²) — `index()` and `rindex()` are O(n) each
- **Space:** O(n)
- **Note:** Clean but not optimal.

---

## 8. Majority Element

**Problem:** Find the element that appears more than `n/2` times. It is guaranteed to always exist.

---

### Approach 1: HashMap ✅

**Intuition:** Count occurrences of each element. Return the one with count > n/2.

```python
def majorityElement(nums: list[int]) -> int:
    count = {}
    n = len(nums)

    for num in nums:
        count[num] = count.get(num, 0) + 1
        if count[num] > n // 2:
            return num

    return -1
```

- **Time:** O(n)
- **Space:** O(n)

---

### Approach 2: Sorting

**Intuition:** If an element appears more than n/2 times, it must occupy the middle position after sorting.

```python
def majorityElement(nums: list[int]) -> int:
    nums.sort()
    return nums[len(nums) // 2]
```

- **Time:** O(n log n)
- **Space:** O(1)

---

### Approach 3: Boyer-Moore Voting Algorithm ✅ Best

**Intuition:** The majority element "cancels out" all other elements. Maintain a candidate and a count. Increment count if the next element matches, otherwise decrement. When count hits 0, switch candidate.

```python
def majorityElement(nums: list[int]) -> int:
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1

    return candidate
```

**Walkthrough:**
```
nums = [2, 2, 1, 1, 1, 2, 2]

num=2: count=0 → candidate=2, count=1
num=2: match → count=2
num=1: no match → count=1
num=1: no match → count=0
num=1: count=0 → candidate=1, count=1
num=2: no match → count=0
num=2: count=0 → candidate=2, count=1

Result: 2 ✅
```

- **Time:** O(n)
- **Space:** O(1) — best possible!

---

## 9. Isomorphic Strings

**Problem:** Return `true` if characters in `s` can be replaced to get `t`. Each character maps to exactly one other, and no two characters map to the same character.

---

### Approach 1: Two HashMaps ✅

**Intuition:** Maintain two maps: `s→t` and `t→s`. For each character pair, check both directions for consistency.

```python
def isIsomorphic(s: str, t: str) -> bool:
    s_to_t = {}
    t_to_s = {}

    for cs, ct in zip(s, t):
        if cs in s_to_t:
            if s_to_t[cs] != ct:
                return False
        else:
            if ct in t_to_s and t_to_s[ct] != cs:
                return False
            s_to_t[cs] = ct
            t_to_s[ct] = cs

    return True
```

**Walkthrough:**
```
s = "egg", t = "add"

('e','a'): s_to_t={e:a}, t_to_s={a:e}
('g','d'): s_to_t={e:a, g:d}, t_to_s={a:e, d:g}
('g','d'): g→d already mapped correctly ✅

Result: True ✅

s = "foo", t = "bar"

('f','b'): s_to_t={f:b}, t_to_s={b:f}
('o','a'): s_to_t={f:b, o:a}, t_to_s={b:f, a:o}
('o','r'): o is mapped to 'a', but got 'r' → False ✅
```

- **Time:** O(n)
- **Space:** O(1) — at most 26×26 entries for ASCII

---

### Approach 2: Index Mapping (Elegant)

**Intuition:** Both strings are isomorphic if the pattern of first appearances is the same in both.

```python
def isIsomorphic(s: str, t: str) -> bool:
    def encode(string):
        mapping = {}
        result = []
        for i, c in enumerate(string):
            if c not in mapping:
                mapping[c] = i
            result.append(mapping[c])
        return result

    return encode(s) == encode(t)
```

**Example:** `"egg"` → `[0, 1, 1]`, `"add"` → `[0, 1, 1]` ✅

- **Time:** O(n)
- **Space:** O(n)

---

### Approach 3: zip and set trick

```python
def isIsomorphic(s: str, t: str) -> bool:
    return len(set(zip(s, t))) == len(set(s)) == len(set(t))
```

**Intuition:** The number of unique pairs must equal the number of unique characters in each string — meaning the mapping is one-to-one.

- **Time:** O(n)
- **Space:** O(n)

---

## 10. Word Pattern

**Problem:** Return `true` if a string `s` follows the same pattern as `pattern`. Each letter in pattern maps to exactly one word, and vice versa.

---

### Approach 1: Two HashMaps ✅

**Intuition:** Very similar to Isomorphic Strings — but now mapping characters to words (and words to characters). Maintain bijective mapping in both directions.

```python
def wordPattern(pattern: str, s: str) -> bool:
    words = s.split()

    if len(pattern) != len(words):
        return False

    char_to_word = {}
    word_to_char = {}

    for c, w in zip(pattern, words):
        if c in char_to_word:
            if char_to_word[c] != w:
                return False
        else:
            if w in word_to_char and word_to_char[w] != c:
                return False
            char_to_word[c] = w
            word_to_char[w] = c

    return True
```

**Walkthrough:**
```
pattern = "abba", s = "dog cat cat dog"

words = ["dog","cat","cat","dog"]

('a','dog'): char_to_word={a:dog}, word_to_char={dog:a}
('b','cat'): char_to_word={a:dog,b:cat}, word_to_char={dog:a,cat:b}
('b','cat'): b→cat ✅
('a','dog'): a→dog ✅

Result: True ✅

pattern = "abba", s = "dog cat cat fish"
('a','dog'), ('b','cat'), ('b','cat'), ('a','fish')
→ a was mapped to 'dog', now gets 'fish' → False ✅
```

- **Time:** O(n) where n is total characters in s
- **Space:** O(m) where m is number of unique words

---

### Approach 2: Index Mapping (Elegant, same idea as Isomorphic)

```python
def wordPattern(pattern: str, s: str) -> bool:
    words = s.split()

    if len(pattern) != len(words):
        return False

    def encode(seq):
        mapping = {}
        result = []
        for i, item in enumerate(seq):
            if item not in mapping:
                mapping[item] = i
            result.append(mapping[item])
        return result

    return encode(pattern) == encode(words)
```

**Example:**
```
pattern = "abba" → [0, 1, 1, 0]
words   = ["dog","cat","cat","dog"] → [0, 1, 1, 0]
→ True ✅
```

- **Time:** O(n)
- **Space:** O(n)

---

### Approach 3: zip + set trick

```python
def wordPattern(pattern: str, s: str) -> bool:
    words = s.split()
    if len(pattern) != len(words):
        return False
    return len(set(zip(pattern, words))) == len(set(pattern)) == len(set(words))
```

- **Time:** O(n)
- **Space:** O(n)

---

## Summary Table

| # | Problem | Best Approach | Time | Space |
|---|---------|--------------|------|-------|
| 1 | Two Sum | HashMap one-pass | O(n) | O(n) |
| 2 | Contains Duplicate | HashSet | O(n) | O(n) |
| 3 | Contains Duplicate II | HashMap / Sliding Window | O(n) | O(min(n,k)) |
| 4 | Valid Anagram | Frequency HashMap | O(n) | O(1) |
| 5 | Intersection of Two Arrays | Two Sets | O(n+m) | O(n+m) |
| 6 | Intersection of Two Arrays II | Frequency HashMap | O(n+m) | O(min(n,m)) |
| 7 | First Unique Character | Two-pass HashMap | O(n) | O(1) |
| 8 | Majority Element | Boyer-Moore Voting | O(n) | O(1) |
| 9 | Isomorphic Strings | Two HashMaps | O(n) | O(1) |
| 10 | Word Pattern | Two HashMaps | O(n) | O(m) |

---

## Key HashMap Patterns to Remember

| Pattern | When to Use | Example |
|--------|-------------|---------|
| **Value → Index** | Need index of a previously seen value | Two Sum |
| **Value → Count** | Frequency analysis | Valid Anagram, Majority Element |
| **Value → Last Index** | Sliding window with constraint | Contains Duplicate II |
| **Bijective Mapping** | One-to-one character/word mapping | Isomorphic Strings, Word Pattern |
| **Set Intersection** | Common elements, unique | Intersection of Arrays I |
| **Count-based Intersection** | Common elements, with frequency | Intersection of Arrays II |
