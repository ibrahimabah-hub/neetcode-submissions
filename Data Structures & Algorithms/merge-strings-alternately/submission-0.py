class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = ""
        while(word1 and word2):
            res = res+word1[0]+word2[0]
            if len(word1)==1:
                word1 = ""
            else:
                word1 = word1[1:]
            if len(word2)==1:
                word2 = ""
            else:
                word2 = word2[1:]

        if word1:
            res = res + word1
        if word2:
            res = res + word2
        return res