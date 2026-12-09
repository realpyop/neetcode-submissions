class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Greedy Algo: Start from the end and shift the goal post until it hit 0
        goal = len(nums) - 1
        
        for i in range(len(nums) - 1, -1, -1):
            # if current index jump is goal, then shift it
            if i + nums[i] >= goal:
                goal = i
            
        # if goal > 0, then it False
        return True if goal == 0 else False
        