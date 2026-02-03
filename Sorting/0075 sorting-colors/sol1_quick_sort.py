class Solution(object):
    def partition(self,data, left, right):
        tmp = data[left]
        while left < right:
            while left < right and data[right] >= tmp:
                right -= 1
            data[left] = data[right]
            while left < right and data[left] <= tmp:
                left+= 1
            data[right] = data[left]
        data[left] = tmp
        return left
    def quick_sort(self,data, left, right):
        if left < right:
            mid = self.partition(data, left, right)
            self.quick_sort(data, left, mid-1)
            self.quick_sort(data, mid+1, right)

    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        self.quick_sort(nums,0,len(nums)-1)
