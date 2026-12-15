class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        l = 0
        res = 0

        for r in range(len(s)):
            while s[r] in charSet: # if char at right pointer is a dup
                # remove left most character from set
                charSet.remove(s[l])
                l += 1
            # by here ther are no duplicates in the set
            charSet.add(s[r]) # add rightmost character 
            res = max(res, r - l + 1)
        return res
