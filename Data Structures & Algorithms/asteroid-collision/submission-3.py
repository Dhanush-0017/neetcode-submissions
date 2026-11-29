class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for i in asteroids:
            if i > 0:
                stack.append(i)
            elif i < 0:
                if stack and stack[-1] < -i:
                    stack.pop()
                    stack.append(i)
                elif stack and stack[-1] + i == 0:
                    stack.pop()
        return stack

        