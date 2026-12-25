class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if not nums:
            return [-1, -1]
        
        def left_bound(x):
            l, r = 0, len(nums)

            while l < r:
                m = (l + r) // 2
                if nums[m] < x:
                    l = m + 1
                else:
                    r = m
            
            return l
        
        left = left_bound(target)

        if left >= len(nums) or nums[left] != target:
            return [-1, -1]
        
        right = left_bound(target + 1) - 1
        return [left, right]
                    