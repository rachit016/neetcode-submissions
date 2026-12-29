class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n

        left = 1
        for i in range(n):
            res[i] = left
            left*=nums[i]

        #print(res)
        right=1

        for i in range(n - 1, -1, -1):
            res[i] *= right          # times product of everything after i
            right *= nums[i]

        return res
            
           

        # l=[]

        # for i in range(len(nums)):

        #     #print(nums)
        #     int_arr=nums.copy()
        #     #print(int_arr)
        #     #print(i)
        #     int_arr.pop(i)
        #     res=1

        #     for j in range(len(int_arr)):
        #         res= res*int_arr[j]

        #     l.append(res)

        # return l
            