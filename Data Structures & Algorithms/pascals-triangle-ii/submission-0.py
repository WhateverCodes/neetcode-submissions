class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        n = [1]
        l = 1
        if rowIndex == 0 : return n
        for i in range(rowIndex) :
            t = [1]
            for j in range(l-1) : t.append(n[j] + n[j+1])
            t.append(1)
            n = t
            l += 1
        return n