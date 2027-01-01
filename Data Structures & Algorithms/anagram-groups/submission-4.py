class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # tuple -> list
        d = defaultdict(list)
        ret = []

        for s in strs:
            arr = [0] * 26
            for c in s:
                arr[ord(c) - ord('a')] += 1

            d[tuple(arr)].append(s)

        for k, v in d.items():
            ret.append(v)

        return ret




