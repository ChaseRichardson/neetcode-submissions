class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        clean = "".join(ch for ch in s if ch.isalnum())
        l, r = 0, len(clean) - 1
        print(clean)

        while l < r:
            
            if clean[l].lower() != clean[r].lower():
                return False

            l += 1
            r -= 1

        return True