
class Solution(object):
    def runningSum(self, nums):
        total = 0
        result = []

        for number in nums:
            total = total + number
            result.append(total)

        return result
