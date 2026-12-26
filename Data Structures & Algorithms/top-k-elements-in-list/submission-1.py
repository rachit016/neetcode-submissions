class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        d = {}

        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1

        sort_d= list(dict(sorted(d.items(), key= lambda item:item[1],reverse=True)[:k]).keys())


        return sort_d