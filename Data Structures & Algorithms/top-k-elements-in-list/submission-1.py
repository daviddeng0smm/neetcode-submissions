from typing import List
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1) Count frequencies
        freq = Counter(nums)  # same as your manual dict, just shorter

        # 2) Buckets: index = frequency, value = list of numbers with that freq
        # Max possible frequency is len(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, f in freq.items():
            buckets[f].append(num)

        # 3) Walk buckets from high to low, gather k elements
        ans = []
        for f in range(len(nums), 0, -1):
            if buckets[f]:
                for num in buckets[f]:
                    ans.append(num)
                    if len(ans) == k:
                        return ans
        return ans  # (fallback; loop will normally return earlier)
