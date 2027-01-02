class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        fx = len(mat2[0])
        fy = len(mat1)
        ans = [([0] * fx) for i in range(fy)]
        x1 = len(mat1[0])
        y1 = len(mat1)
        x2 = len(mat2[0])
        y2 = len(mat2)
        for i in range(y1) :
            for j in range(x2) :
                t = 0
                for k in range(x1) :
                    t += mat1[i][k]*mat2[k][j]
                ans[i][j] = t
        return ans