class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        m=sum(nums)
        for i in range(len(nums)):
            left=sum(nums[:i])
            right=m-left-nums[i]
            if left==right:
                return i
        return -1