class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1

        maxLeft = height[l]
        maxRight = height[r]

        res = 0

        while l < r:
            if maxLeft < maxRight:
                l += 1
                maxLeft = max(maxLeft, height[l])
                res += max(0, min(maxLeft, maxRight) - height[l])
            else:
                r -= 1
                maxRight = max(maxRight, height[r])
                res += max(0, min(maxLeft, maxRight) - height[r])

        return res