class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_table = {nums[0]: 0}

        for i in range(1, len(nums)):
            res = target - nums[i]
            if res in hash_table:
                return [hash_table[res], i]
            
            if nums[i] not in hash_table:
                hash_table[nums[i]] = i