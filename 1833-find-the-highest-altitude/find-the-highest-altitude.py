class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        
        altitude = 0
        highest = 0
        for i in gain:
            altitude += i
            if altitude > highest:
                highest = altitude
        return highest



