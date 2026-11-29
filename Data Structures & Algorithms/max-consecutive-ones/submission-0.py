class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count = 0
        count = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            if i == len(nums)-1 or nums[i] != 1:
                if count >= max_count:
                    max_count = count 
                count = 0 
        return max_count 
        