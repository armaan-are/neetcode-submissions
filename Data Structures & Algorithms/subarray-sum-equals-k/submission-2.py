class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mapping = {0: 1}
        _sum = 0
        count = 0
        for num in nums:
            _sum += num
            complement = _sum - k
            if complement in mapping:
                count += mapping[complement]
            if _sum in mapping:
                mapping[_sum] += 1
            else:
                mapping[_sum] = 1
                    
        return count