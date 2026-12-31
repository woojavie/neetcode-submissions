class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countMap = {} # value : count
        # bucket sort
        countBucket = [[] for i in range(len(nums) + 1)]
        # list of list of num, each index is freq
        # iterate through nums, add count to map
        for n in nums: 
            countMap[n] = 1 + countMap.get(n, 0)
        # loop through map, add to bucket
        for key,value in countMap.items():
            countBucket[value].append(key)
        # loop through bucket backwards
        res = []
        for i in range(len(countBucket) - 1, 0, -1):
            for x in countBucket[i]:
                res.append(x)
                if len(res) == k:
                    return res
            
        # add num into res list until len == topKFrequent
        