class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # O(nlogn) : sorted first by first value of all intervals
        intervals.sort(key = lambda i : i[0])
        valid_intervals = [intervals[0]]
        removed = 0

        # Loop through all intervals and if it overlapped then don't add to valid_interval
        for start, end in intervals[1:]:
            lastEnd = valid_intervals[-1][1]

            # Not overlapping case
            if start >= lastEnd:
                valid_intervals.append([start, end])
            # Overlappin case
            else:
                removed += 1
                if end < lastEnd:
                    valid_intervals.pop()
                    valid_intervals.append([start, end])

        
        return removed