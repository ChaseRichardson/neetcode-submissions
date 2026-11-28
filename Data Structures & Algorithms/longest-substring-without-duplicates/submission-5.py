class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l, long = 0, 0
        subStr = set()

        for c in s:

            while c in subStr:
                subStr.remove(s[l])
                l += 1

            subStr.add(c)
            long = max(long, len(subStr))

        return long

            

            

