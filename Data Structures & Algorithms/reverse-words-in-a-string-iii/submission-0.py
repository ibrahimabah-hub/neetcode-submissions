class Solution:
    def reverseWords(self, s: str) -> str:
        
        words = s.split()

        for j in range(len(words)):
            word = words[j]
            w = ""
            for i in range(len(word)):
                w = word[i]+w
                #print(w)
            words[j] = w

        return " ".join(words)
