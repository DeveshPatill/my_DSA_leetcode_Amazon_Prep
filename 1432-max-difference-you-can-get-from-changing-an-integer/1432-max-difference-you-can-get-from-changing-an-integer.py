class Solution(object):
    def maxDiff(self, num):
        """
        :type num: int
        :rtype: int
        """
        a, b = str(num), str(num)

        for digit in a:
            if digit != "9":
                a = a.replace(digit, "9")
                break

        for i, digit in enumerate(b):
            if i == 0 and digit != "1":
                b = b.replace(digit, "1")
                break
                
            elif digit != "0" and digit != "1":
                b = b.replace(digit, "0")
                break

        return int(a) - int(b)

        