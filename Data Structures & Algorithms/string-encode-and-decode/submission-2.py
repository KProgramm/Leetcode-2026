class Solution:

    def encode(self, strs: List[str]) -> str:
        #you're given a list of strings -> make them into one string. 
        #then have to separate back into the original list of strings. 
        #one way i can think of is to separate each word with a barrier
        #like a space or a $ sign. let's go with dollar

        #for encode, return a string. 
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        #for this, the given string should be like this:
        # ['hello', 'world', 'love'] => '5#hello5#world4#love'

        final = []
        index = 0
        while index < len(s):
            l = ""
            while s[index] != "#":
                l += s[index]
                index += 1
            index += 1
            length = int(l)
            word = ""
            for i in s[index: index + length]:
                word += i
            index += length
            final.append(word)
        return final
            

            
                 
            
