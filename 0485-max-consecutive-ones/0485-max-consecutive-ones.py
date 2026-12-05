class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        curr_count=0
        max_count=0

        for num in nums:
            if num==1:
                curr_count+=1
                if curr_count>max_count:
                    max_count=curr_count
            else:
                curr_count=0
        return max_count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna