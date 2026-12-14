class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        size = len(numbers)
        L, R = 0, size-1
        
        while L != R: # just keep going till we return
            sum = numbers[L] + numbers[R]
            if sum == target:
                return [L+1, R+1] # 1 indexed
            elif sum > target:
                R -= 1
            else: 
                L += 1
                