class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # Verify if Solution exist
        if sum(gas) < sum(cost):
            return -1
        
        total = 0
        starting_pos = 0
        for i in range(len(gas)):
            total += (gas[i] - cost[i])
            if total < 0:
                total = 0
                starting_pos = i + 1
            
            # We know for sure that one position will work  because we verify if the solution exist already
        
        return starting_pos
