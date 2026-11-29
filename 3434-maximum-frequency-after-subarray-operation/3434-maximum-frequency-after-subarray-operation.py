class Solution(object):
    def maxFrequency(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        count_k = nums.count(k)
        max_gain = 0

        for num in set(nums):
            if num == k:
                continue
            
            curr_gain = 0
            for value in nums:
                if value == num:
                    curr_gain += 1
                elif value == k:
                    curr_gain -= 1

                curr_gain = max(curr_gain,0)
                max_gain = max(max_gain, curr_gain)
        return count_k + max_gain

            

        


                



        
        