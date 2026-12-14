class Solution:
    # need a unique delimiter that wouldn't show up
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res = res + str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res, i = [], 0 #pointer i to tell us where we are in the input string

        # read each character until we reach delimiter
        while i < len(s): #while i is still in bounds of input string
            # pointer for current character
            j = i
            while s[j] != "#": # until we reach the delimiter reach the length
                j += 1
            length = int(s[i:j]) # not including index j; also convert to integer
            res.append(s[j+1 : j + 1 + length]) # gets us our entire string 
            i = j + 1 + length # set the beginning to next string

        return res