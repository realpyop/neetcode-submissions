class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # Hashmap: char -> last index in s
        lastIndex = {}
        for idx, c in enumerate(s):
            lastIndex[c] = idx
        
        # Sliding window for each partition
        res = []
        size, end = 0, 0
        for idx, c in enumerate(s):
            size += 1
            end = max(lastIndex[c], end)

            # Stop partition
            if idx == end:
                res.append(size)
                size = 0
        
        return res