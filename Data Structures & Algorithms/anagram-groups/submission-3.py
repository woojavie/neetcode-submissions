class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {} # sorted str : list of strs
        for s in strs:
            sortedS = sorted(s)
            if tuple(sortedS) in hashMap:
                hashMap[tuple(sorted(s))].append(s)
            else:
                hashMap[tuple(sorted(s))] = [s]
        res = []
        for i in hashMap:
            res.append(hashMap[i])
        return res