class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 2:
            return [0,1]

        mp = {}
        for i, num in enumerate(nums):
            mp[num] = i

        for i, num in enumerate(nums):
            comp = target - num
            if comp in mp and mp[comp] != i:
                if mp[comp] < i:
                    return [mp[comp], i]
                else:
                    return [i, mp[comp]]
                