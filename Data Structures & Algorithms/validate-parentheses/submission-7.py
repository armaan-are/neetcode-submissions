class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {"}" : "{", ")": "(", "]":"["}
        stack = []
        for char in s:
            if char in mapping.values():
                stack.append(char)
            elif char in mapping.keys():
                if len(stack) == 0 or stack.pop() != mapping[char]:
                    return False
        return not stack 