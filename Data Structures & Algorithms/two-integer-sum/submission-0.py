class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Hashset = set(nums)
        for i, n in enumerate(nums):
            if target - n in Hashset:
                for j, m in enumerate(nums):
                    if m == target - n and j != i:
                        return [i,j]
                
