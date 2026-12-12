class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)

        max_sum = float('-inf')
        sum = 0
        for i in range(0,n):
            sum+=nums[i]
            max_sum = max(sum,max_sum)
            if sum<0:
                sum = 0
        return max_sum



