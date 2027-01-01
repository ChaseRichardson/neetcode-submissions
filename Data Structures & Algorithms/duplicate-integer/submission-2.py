class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        m = defaultdict(int)

        for num in nums:
            if m[num] > 0:
                return True

            m[num] += 1

        return False