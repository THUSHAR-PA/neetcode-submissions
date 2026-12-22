class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = {}
        maxx = float("-infinity")
        res = 0
        for i in nums:
            hashmap[i] = hashmap.get(i,0)+1
        for  i,n in hashmap.items():
            if n > maxx:
                res = i 
                maxx = n
        return res

    