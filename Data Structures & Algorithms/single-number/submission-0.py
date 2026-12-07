class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        test = 0
        for num in nums:
            test  ^= num
        return test