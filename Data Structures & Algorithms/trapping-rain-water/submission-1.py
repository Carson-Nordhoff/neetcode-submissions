class Solution:
    def trap(self, height: List[int]) -> int:

        max_left = [0]*len(height)
        max_right = [0]*len(height)

        max_l = 0
        max_r = 0

        for i, num in enumerate(height):

            max_left[i] = max_l

            if num > max_l:
                max_l = num

        for i, num in enumerate(height[::-1]):

            max_right[i] = max_r

            if num > max_r:
                max_r = num

        max_right = max_right[::-1]

        potential_water = [min(max_left[i], max_right[i]) for i in range(len(height))]

        water = [v-height[i] if v-height[i] > 0 else 0 for i, v in enumerate(potential_water)]

        return sum(water)
        