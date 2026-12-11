class Solution:
    def trap(self, height: List[int]) -> int:
        trapped_w = 0
        l,r = 0, len(height)-1
        left_max = height[l]
        rigth_max = height[r]

        while l < r:
            if left_max < rigth_max:
                trapped_w += left_max - height[l]
                l += 1
                left_max = max(left_max, height[l])
            else:
                trapped_w += rigth_max - height[r]
                r -= 1
                rigth_max = max(rigth_max, height[r])
        return trapped_w