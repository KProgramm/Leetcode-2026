class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #array of strings: ['', '', 'a', 'a']
        #dict: {[number of characters in the word]: [str, str]}

        seen = defaultdict(list)

        for str in strs:
            num = [0]*26
            for s in str:
                num[ord(s) - ord('a')] += 1
            seen[tuple(num)].append(str)
        
        return list(seen.values())
        