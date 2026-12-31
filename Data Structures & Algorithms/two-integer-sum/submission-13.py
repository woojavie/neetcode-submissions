class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {} # val, index
        
        for n in range(len(nums)):
            diff = target - nums[n]
            if diff in hashMap:
                return [hashMap[diff], n]
            hashMap[nums[n]] = n
                    