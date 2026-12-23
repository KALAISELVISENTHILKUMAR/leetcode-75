class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s1=[]
        for x in s:
            if s1 and x=='#':
                s1.pop()
            elif x!='#':
                s1.append(x)
        s2=[]
        for x in t:
            if s2 and x=='#':
                s2.pop()
            elif x!='#':
                s2.append(x)
        return s1==s2