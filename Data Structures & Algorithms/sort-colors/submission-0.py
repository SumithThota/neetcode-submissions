class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # k=[0,1,2]
        # for i in range(len(nums)):
        #     for j in range(i,len(nums)):
        #         if(len(k)!=0 and nums[j]==k[0]):
        #             t=nums[i]
        #             nums[i]=nums[j]
        #             nums[j]=t
        #         i=i+1
        #     if k:
        #         k.pop(0)
            # break
        


        k = [0, 1, 2]
        i = 0

        for x in k:
            for j in range(i, len(nums)):
                if nums[j] == x:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
        