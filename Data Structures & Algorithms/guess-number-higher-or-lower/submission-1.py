# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        # set initial pointers
        L, R = 1, n

        while L <= R:
            #compute mid
            M = (L+R) // 2 # // rounds down (floor division)

            result = guess(M)

            if result == 0: # correct
                return M
            elif result == -1: # guess is too big
                R = M - 1
            else: # guess is too small
                L = M + 1
        
        return -1

        