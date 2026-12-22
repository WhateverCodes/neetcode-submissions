class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        ans = 1
        p = 0
        t = 0
        l = len(source)
        while p < len(target) :
            while t < l and source[t] != target[p] : t += 1
            if t == l :
                ans += 1
                t = 0
                while t < l and source[t] != target[p] : t += 1
                if t == l : return -1
            p += 1
            t += 1
        return ans