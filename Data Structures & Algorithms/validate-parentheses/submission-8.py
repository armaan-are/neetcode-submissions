class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {"}":"{", "]":"[", ")":"("}
        stack = []
        for char in s:
            if char in mapping.values():
                stack.append(char)
            elif char in mapping.keys():
                if not stack or stack.pop() != char:
                    return False
        return not stack