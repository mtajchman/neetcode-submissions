class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        # empty array with empty arrays inside: 1 per size of input plus one
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            # update the count by adding 1 to whatever it was
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq[c].append(n) # value n occurs c times
        
        res = []
        for i in range(len(freq) - 1, 0, -1): #decrement by -1
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
