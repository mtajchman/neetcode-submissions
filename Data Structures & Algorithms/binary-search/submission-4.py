class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # set index boundary pointers
        L, R = 0, len(nums) - 1

        while L <= R:
            M = (L+R) // 2

            if nums[M] == target:
                return M
            elif nums[M] > target: # num too big
                R = M - 1
            else: # num too small
                L = M + 1
        
        return -1
