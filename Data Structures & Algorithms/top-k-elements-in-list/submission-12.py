class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencyCounter = {}
        maxFreq = 0
        for num in nums:
            if num in frequencyCounter:
                frequencyCounter[num] += 1
            else:
                frequencyCounter[num] = 1
            if maxFreq < frequencyCounter[num]:
                maxFreq = frequencyCounter[num]

        # Use lists inside each bucket so ties don't overwrite each other
        bucSortArry = [[] for _ in range(maxFreq + 1)]

        for num, freq in frequencyCounter.items():
            bucSortArry[freq].append(num)

        answer = []
        for freq in range(maxFreq, 0, -1):
            for num in bucSortArry[freq]:
                answer.append(num)
                if len(answer) == k:
                    return answer

        return answer