class Solution(object):
    def equalSubstring(self, s, t, maxCost):
        max_len = 0
        left = 0
        curr = 0
        for right in range(len(s)):
            curr += abs(ord(s[right]) - ord(t[right]))
            while curr > maxCost:
                curr -= abs(ord(s[left]) - ord(t[left]))
                left += 1
            max_len = max(max_len, right - left + 1)
        return max_len




        