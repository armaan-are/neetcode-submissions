class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        deflectionPoint = 0
        while left < right:
            mid = (left+right) // 2
            if nums[mid+1] > nums[mid]:
                deflectionPoint = mid
            elif nums[mid+1] < nums[mid]:
                left = mid + 1
            elif nums[mid - 1]  > nums[mid]:
                right = mid - 1
        if nums[deflectionPoint] < target:
            right = deflectionPoint
        else:
            left = deflectionPoint
        while left <= right:
            mid = (left + right ) // 2
            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                return mid
        return -1
