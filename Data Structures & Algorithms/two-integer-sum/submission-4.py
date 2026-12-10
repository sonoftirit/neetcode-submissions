class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_elements = {} # {number:index}

        for i,n in enumerate(nums):
            difference = target - n

            if difference in seen_elements:
                return [seen_elements[difference], i]

            seen_elements[n] = i
        