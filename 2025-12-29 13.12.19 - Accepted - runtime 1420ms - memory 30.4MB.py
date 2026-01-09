class Solution:
    def maxRunTime(self, n: int, batteries: List[int]) -> int:
        # Binary search for the answer
        total = sum(batteries)
        left, right = 1, total // n
        
        while left < right:
            mid = (left + right + 1) // 2
            # Check if we can run n computers for mid minutes
            # Each battery can contribute at most mid minutes
            power = sum(min(b, mid) for b in batteries)
            if power >= n * mid:
                left = mid
            else:
                right = mid - 1
        
        return left