class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        # loop through each number
        for n in nums:
            count[n] = 1 + count.get(n, 0) #return 0 if n is not found
        
        # sort by freq desc (highest freq first)
        # sortedDict = dict(sorted(hashmap.items(), key=lambda item: item[1], reverse=True))
        arr = []
        for n, c in count.items():
            arr.append([c, n])
        arr.sort()

        # return keys of k first elements in hash
        # return list(islice(sortedDict, k))
        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        return res
        