class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        bank = collections.Counter(chars)

        out = 0

        for word in words:
            good = True
            for char, count in collections.Counter(word).items():
                if char not in bank or bank[char]<count:
                    good = False
                    break
            if good:
                out+=len(word)

        return out