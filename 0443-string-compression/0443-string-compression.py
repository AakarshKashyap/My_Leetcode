class Solution(object):
    def compress(self, chars):
        i = 0
        curr = 0
        while i < len(chars):
            char = chars[i]
            count = 0
            while i < len(chars) and chars[i] == char:
                count += 1
                i+=1
            chars[curr] = char
            curr += 1
            if count > 1:
                for digit in str(count):
                    chars[curr] = digit
                    curr += 1
        return curr


        