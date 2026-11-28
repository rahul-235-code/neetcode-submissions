class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights) - 1
        res = min(heights[r],heights[l]) * (r-l)

        while r>l:
            if res < min(heights[r],heights[l]) * (r-l):
                res = min(heights[r],heights[l]) * (r-l)
            if heights[l] <= heights[r]:   
                l+=1
            else:
                r-=1
        return res

        print(res)   
        