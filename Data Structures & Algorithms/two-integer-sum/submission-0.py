class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for index, i in enumerate(nums):
            diff = target - i

            if i in seen:
                return [seen[i], index]
            else:
                seen[diff] = index