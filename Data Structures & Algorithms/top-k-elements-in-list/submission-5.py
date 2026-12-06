class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == 1:
            return nums

        bucket = [[] for _ in range(len(nums)+1)]
        mp = {}

        for num in nums:
            if num in mp:
                mp[num] += 1
            else:
                mp[num] = 1

        for num in mp:
            bucket[mp[num]].append(num)
        
        freqs = []
        i = len(bucket) - 1
        while k:
            while bucket[i] and k:
                freqs.append(bucket[i].pop())
                k -= 1
            i -= 1
        return freqs


        

        


        
        
        
            


        