class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen={}
        for i,x in enumerate(nums):
            k=target-x
            if k in seen:
                return [i,seen[k]]
            else:
                seen[x]=i
        return []