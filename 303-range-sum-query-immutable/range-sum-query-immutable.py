class NumArray:

    def __init__(self, nums: list[int]):
        self.summs=[0]
        summ=0

        for i,n in enumerate(nums):
            summ+=n
            self.summs.append(summ)

    def sumRange(self, left: int, right: int) -> int:
        
        return self.summs[right+1]-self.summs[left]

        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)