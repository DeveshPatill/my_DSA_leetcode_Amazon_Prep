class Solution(object):
    def numberToWords(self, num):
        """
        :type num: int
        :rtype: str
        """
        if num == 0:
            return "Zero"
        return self.helper(num)

    def helper(self, num):
        unitsPlace = ["","One","Two","Three","Four","Five","Six","Seven","Eight","Nine"]
        teensPlace = ["Ten","Eleven","Twelve","Thirteen","Fourteen","Fifteen","Sixteen","Seventeen","Eighteen","Nineteen"]
        tensPlace = ["","Ten","Twenty","Thirty","Forty","Fifty","Sixty","Seventy","Eighty","Ninety"]

        million = 1000000
        billion = 1000000000

        if num < 10:
            return unitsPlace[num]
        if num < 20:
            return teensPlace[num-10]
        if num < 100:
            return tensPlace[num//10] + (" " + self.helper(num%10) if num%10 > 0 else "")
        if num < 1000:
            return self.helper(num//100) + " Hundred" + (" "+self.helper(num%100) if num%100 > 0 else "")
        if num < million:
            return self.helper(num//1000) + " Thousand" + (" "+self.helper(num%1000) if num%1000 > 0 else "")
        if num < billion:
            return self.helper(num//million) + " Million" + (" "+self.helper(num%million) if num%million > 0 else "")
        return self.helper(num//billion) + " Billion" + (" "+self.helper (num%billion) if num%billion > 0 else "")
        

         
        
        