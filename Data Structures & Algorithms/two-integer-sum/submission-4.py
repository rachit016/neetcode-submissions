class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        mapp={}

        for i,val in enumerate(nums):
            mapp[val]=i

        for i,val in enumerate(nums):

            diff = target - val
            if diff in mapp and mapp[diff]!=i:
                return [i,mapp[diff]]

        return []
        # indx = []
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i]+nums[j]==target:
        #             indx.append(i)
        #             indx.append(j)


        # return indx