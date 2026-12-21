class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {
            '(': ')',
            '{': '}',
            '[': ']'
        }

        for c in s:
            if c == '(' or c == '{' or c == '[':
                stack.append(c)
            elif not stack:
                # first char is a closing bracket
                return False
            else:
                prev = stack.pop()
                #check if they match
                if c != d[prev]:
                    return False

        # no closings for openings
        if stack:
            return False

        return True