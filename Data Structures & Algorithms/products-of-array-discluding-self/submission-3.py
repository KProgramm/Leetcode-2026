class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        let's do in O(n^2) first
        out array
        for each number, iterate the entire array but that number
        keep track of the product, add it to the out array at that position
        """
        #this works, but we need to try to get in O(n)
        # out = [1] * len(nums)

        # for i in range(len(nums)):
        #     for j in range(len(nums)):
        #         if j != i:
        #             out[i] *= nums[j]
        # return out

        """
        for O(n), we can loop thru the array multiple times, and it'd still be O(n)
        product of an index is (product of everything to it's left) * (its right)
        so looop thru left to right once to keep track of everything on the left
        left = [*, *, *, *]

        product of everything for index 0 is 1


        and loop thru right to left (backwards) to keep track of all products on the right
        right = [*, *, *, *]
        product of everything to index len(nums) - 1 is also 1

        """

        #lets build left first
        prod_left = [1] * len(nums) #[1,1,1,1]
        prod_right = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                continue
            #i is now 1
            prod_left[i] = prod_left[i-1] * nums[i-1]
        #left products should be built now

        #right products
        for i in range(len(nums)-1, -1, -1):
            if i == len(nums) - 1:
                continue
            #i is now 2

            prod_right[i] = prod_right[i+1] * nums[i+1]
        #right products should be built now too..

        result = [0] * len(nums)
        for i in range(len(result)):
            result[i] = prod_left[i] * prod_right[i]
        return result





