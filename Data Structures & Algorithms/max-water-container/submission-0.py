class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        brute force:
        - compute water for each pair of bars
        - find the maximum after combining 
        - keep doing for each combination until you find the maximum 
        O(n^2)
        

        optimal: 
        - use two-pointer method, one at beginning, one at end
        - move the pointer that has shorter height because the amount   
        of water is capped by the height of the shorter bar
        - keeping the taller bar is more optimal (greedy)
        - we go through each bar only one time so it is a O(n) time
        - space is essentially constant bc we only use one variable to  
        keep track of the max water
        """

        max_water = 0
        left, right = 0, len(heights)-1
        
        while left <= right:
            width = right-left

            if heights[left] > heights[right]:
                area = width * heights[right]
                right -= 1
            else:
                area = width * heights[left]
                left += 1

            max_water = max(max_water, area)

        return max_water

