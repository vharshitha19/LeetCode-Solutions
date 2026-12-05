class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        exp=(n*(n+1))//2
        act=sum(nums)
        return exp-act

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna