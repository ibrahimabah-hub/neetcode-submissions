class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        def isPal(word):
            for i in range(len(word)//2):
                if word[i]!=word[-i-1]:
                    return False
            return True

        for word in words:
            if isPal(word):
                return word

        return ""
