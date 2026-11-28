class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l, long = 0, 0
        subStr = set()

        for r, c in enumerate(s):

            while c in subStr:
                subStr.remove(s[l])
                l += 1

            subStr.add(c)
            long = max(long, len(subStr))

        return long

            

            

