class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
       s=set(nums)
       lc=len(nums)
       sc=len(s)
    #    return s
       if(sc!=lc):
        return True
       else:
        return False