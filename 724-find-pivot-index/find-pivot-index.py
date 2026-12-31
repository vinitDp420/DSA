class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = sum(nums)
        left_window = 0
        right_window = total
        for i , num in enumerate(nums):
            right_window -= num
            if left_window == right_window:
                return i
            left_window += num
        return -1