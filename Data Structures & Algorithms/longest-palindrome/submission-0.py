class Solution:
    def longestPalindrome(self, s: str) -> int:
        odd = 0
        ans = 0
        for i in range(26) :
            c = s.count(chr(ord('a') + i))
            ans += c//2
            if c%2 == 1 : odd = 1
        for i in range(26) :
            c = s.count(chr(ord('A') + i))
            ans += c//2
            if c%2 == 1 : odd = 1
        return ans*2+odd