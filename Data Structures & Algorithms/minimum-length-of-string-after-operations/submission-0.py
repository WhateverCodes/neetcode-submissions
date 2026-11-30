class Solution:
    def minimumLength(self, s: str) -> int:
        ans = 0
        for i in range(26) :
            l = chr(ord('a') + i)
            c = s.count(l)
            if c%2 == 1 : ans += 1
            elif c == 0 : continue
            else : ans += 2
        return ans