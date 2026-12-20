class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        n = len(chars)
        w = 0
        i = 0
        while i < n:
            ch = chars[i]
            j=i
            while j < n and chars[j] == ch:
                j += 1
            count = j - i
            chars[w] = ch
            w += 1
            if count > 1:
                for d in str(count):
                    chars[w] = d
                    w += 1
            i = j
        return w