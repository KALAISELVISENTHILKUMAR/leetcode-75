class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack=[]
        for x in asteroids:
            alive=True
            while stack and stack[-1]>0 and x<0:
                top=stack[-1]
                if top<abs(x):
                    stack.pop()
                elif top==abs(x):
                    stack.pop()
                    alive=False
                    break
                else:
                    alive=False
                    break
            if alive:
                stack.append(x)
        return stack