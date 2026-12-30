class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq:dict={}
        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1
                # found:bool = True
        for i in range(len(s)):
            if(freq[s[i]] == 1):
                return i
        return -1  