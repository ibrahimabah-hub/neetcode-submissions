class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        count1 = collections.Counter(s1.split())
        count2 = collections.Counter(s2.split())

        output = []
        for word, count in count1.items():
            if word not in count2 and count==1:
                output.append(word)
        for word, count in count2.items():
            if word not in count1 and count==1:
                output.append(word)

        return output