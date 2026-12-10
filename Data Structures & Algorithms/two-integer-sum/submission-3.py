class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i, n in enumerate(nums):
            res = target - n
            if res in map:
                return [map[res], i]
            map[n] = i
        return {}
        