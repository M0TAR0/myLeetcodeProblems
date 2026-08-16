class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """

        maxLength = 0
        currentSubstring = set()

        left = 0
        right = 0

        for x in s:
            if x in currentSubstring:
                currentLength = right-left
                left +=1
                
                if currentLength > maxLength:
                    maxLength = right-left

            
            right +=1

        return maxLength
