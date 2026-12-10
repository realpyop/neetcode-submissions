class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # O(nlogn) -> sorting the intervals, the first value of all intervals
        intervals.sort(key = lambda i : i[0])
        output = [intervals[0]]

        # Go through every intervals after intervals[0] and if they're overlapping, merge it with most recent from output
        for start, end in intervals[1:]:
            lastEnd = output[-1][1]

            # Overlapping case
            if start <= lastEnd:
                output[-1][1] = max(lastEnd, end)   # Max because of case [1, 5], [2, 4] -> [1, 5]
            else:
                output.append([start, end])
        
        return output