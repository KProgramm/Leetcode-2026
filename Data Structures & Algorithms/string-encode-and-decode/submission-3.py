class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for i in strs:
            result += str(len(i)) + "#" + i

        return result

    def decode(self, s: str) -> List[str]:

        result = []
        index = 0

        while index < len(s):
            l = ""
            while s[index] != "#":
                l+= s[index]
                index += 1
            index += 1
            length = int(l) #times to run the loop/where to stop
            word = ""
            for i in s[index: index + length]:
                word += i
            index += length
            result.append(word)
        return result

