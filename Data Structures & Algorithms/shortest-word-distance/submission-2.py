class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        prev = -1
        res = len(wordsDict)
        for i, word in enumerate(wordsDict):
            if word == word1 or word == word2:
                if prev != -1 and wordsDict[prev] != word:
                    res = min(res, i - prev)
                prev = i
        return res