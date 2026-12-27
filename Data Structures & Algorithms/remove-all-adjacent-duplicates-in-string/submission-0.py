class Solution:
    def removeDuplicates(self, s: str) -> str:
        ans = []
        for ch in s :
            if len(ans) == 0 : ans.append(ch)
            elif ans[-1] == ch : ans.pop()
            else : ans.append(ch)
        return ''.join(ans)