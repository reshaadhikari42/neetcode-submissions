"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        #i got the idea that we need to save endings to know when the room becomes available but didn't think of using heap
        #we don't care about overlapping, we just check the end of the earliest and current start
        if not intervals: return 0
        intervals = sorted(intervals, key = lambda x:x.start)
        heap = [(intervals[0].end)]
        count = 1
        for i in range(1, len(intervals)):
            if heap[0] <= intervals[i].start: #if any room empty. we don't care about overlapping with the previous anymore.
                heapq.heappop(heap) #removing this end cause we are using this room
            else: #if no room empty
                count += 1
            heapq.heappush(heap, (intervals[i].end))
        return count