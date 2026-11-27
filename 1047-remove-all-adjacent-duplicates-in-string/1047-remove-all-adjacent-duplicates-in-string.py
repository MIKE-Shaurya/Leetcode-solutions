class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []

        for hh in s:
            if stack and stack[-1] == hh:
                stack.pop()
            else:
                stack.append(hh)

        return "".join(stack)