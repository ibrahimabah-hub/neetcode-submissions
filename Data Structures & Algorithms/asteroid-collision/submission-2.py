class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        last = []

        stack = [asteroids]

        while stack:
            cur = stack.pop().copy()
            #print(f"testing {cur}")
            l = 0
            while l <len(asteroids)-1:
                if asteroids[l]<0 or asteroids[l+1]>0:
                    #print(f"{asteroids[l]} not a left")
                    l+=1
                elif abs(asteroids[l+1])<abs(asteroids[l]):
                    asteroids.pop(l+1)
                elif abs(asteroids[l+1])==abs(asteroids[l]):
                    asteroids.pop(l+1)
                    asteroids.pop(l)
                else:
                    asteroids.pop(l)
            if cur == asteroids:
                return cur
            stack.append(asteroids)
        return asteroids
                
                
