class Solution(object):
    def characterReplacement(self, s, k):
        freq = {}
        l = maxi = max_freq = 0
        for r in range(len(s)):
            if s[r] in freq:
                freq[s[r]] += 1
            else:
                freq[s[r]] = 1
            max_freq = max(max_freq, freq[s[r]])
            while (r - l + 1) - max_freq > k:
                freq[s[l]] -= 1
                l += 1
            maxi = max(maxi, r - l + 1)
        return maxi

       
        