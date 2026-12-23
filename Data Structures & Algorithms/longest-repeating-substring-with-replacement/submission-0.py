class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        res = 0
        l = 0
        
        for r in range(len(s)):
            cur = r - l + 1
            freq[s[r]] += 1
            if cur - max(freq.values()) <= k:
                res = max(res, cur)
            else:
                res = max(res, cur - 1)
                freq[s[l]] -= 1
                l += 1

        return res