class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1
        numset = set()
        output = 0
        for num in nums:
            numset.add(num)
        for i in range(len(nums)):
            if nums[i] -1 not in numset:
                x = 1
                count = 1
                while nums[i] + x in numset:
                    count += 1
                    output = max(output, count)
                    x += 1
        return output