class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        q=len(nums)/2
        s=set(nums)
        f={}
        for i in nums:
            f[i] = f.get(i, 0) + 1
        for k,v in f.items():
            if(v>q):
                return k
            