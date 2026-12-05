class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mapping = {0:1}
        count = 0
        sums = 0
        for num in nums:
            sums += num
            complement = sums - k
            if complement in mapping:
                mapping[complement] += 1
                count += mapping[complement]
            else:
                mapping[sums] = 1
        return count