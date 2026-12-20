class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        ans = []
        if m*n == len(original) :
            for i in range(m) :
                t = original[i*n : i*n+n]
                ans.append(t)
        return ans