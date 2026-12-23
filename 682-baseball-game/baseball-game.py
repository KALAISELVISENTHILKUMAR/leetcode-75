class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack=[]
        for x in operations:
            if x not in ['+','D','C']:
                stack.append(int(x))
            elif x=='+':
                stack.append(stack[-1]+stack[-2])
            elif x=='D':
                stack.append(stack[-1]*2)
            elif x=='C':
                stack.pop()
        return sum(stack)