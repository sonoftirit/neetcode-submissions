class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * (2*len(nums))
        k = 0
        for i in range(len(ans)):
            if k == len(nums):
                k = 0
            ans[i] = nums[k]
            k += 1
        return ans