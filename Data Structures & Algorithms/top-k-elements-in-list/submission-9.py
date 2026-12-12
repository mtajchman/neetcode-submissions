class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        # loop through each number
        for n in nums:
            if n not in hashmap:
                hashmap[n] = 1
            else:
                hashmap[n] += 1
        
        # sort by freq desc (highest freq first)
        sortedDict = dict(sorted(hashmap.items(), key=lambda item: item[1], reverse=True))

        # return keys of k first elements in hash
        return list(islice(sortedDict, k))
        