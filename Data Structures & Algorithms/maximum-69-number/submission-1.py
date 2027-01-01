class Solution:
    def maximum69Number(self, num: int) -> int:
        s = str(num)
        pos = -1
        for i in range(len(s)) :
            if s[i] == '6' :
                pos = i
                break
        if pos == -1 : return num
        ans = s[:pos] + '9' + s[pos+1:]
        return int(ans)