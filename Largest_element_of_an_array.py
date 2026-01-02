# https://www.geeksforgeeks.org/problems/largest-element-in-array4009/1
class Solution:
    def largestElement(self, nums):
        if not nums:
            raise ValueError("Empty list")

        lar = nums[0]
        for num in nums[1:]:
            if num > lar:
                lar = num
        return lar
