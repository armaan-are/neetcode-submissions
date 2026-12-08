class Solution:
    def rob(self, nums: List[int]) -> int:
        previous = 0
        two_houses = 0
        for house in nums:
            temp = max(house + two_houses, previous)
            two_houses = previous
            previous = temp
        return previous