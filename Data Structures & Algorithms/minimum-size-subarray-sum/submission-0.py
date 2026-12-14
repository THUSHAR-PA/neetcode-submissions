class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0 
        summ = 0
        minn = float("inf")
        for i in range(len(nums)):
            summ += nums[i] 
            while summ >= target:
                size = (i-l)+1
                minn = min(size,minn)
                summ -= nums[l]
                l +=1 
        if minn == float("inf"):
            return 0 
        else:
            return minn
