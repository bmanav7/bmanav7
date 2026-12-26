# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         printed=False
#         for index, numbs in enumerate(nums):
#             if(target-numbs in nums):
#                 ind=nums.index(target-numbs)
#                 if(ind != index):
#                     a=[]
#                     a.append(index)
#                     a.append(ind)
#                     # print("[",end="")
#                     # print(a[0],end="")
#                     # print(',',end="")
#                     # print(a[1],end="")
#                     # print("]",end="")
#                     return a

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        index_map = {val: idx for idx, val in enumerate(nums)}
        for index, numbs in enumerate(nums):
            ind=index_map.get(target-numbs)
            if( ind is not None):
                if(ind != index):
                    a=[]
                    a.append(index)
                    a.append(ind)
                    # print("[",end="")
                    # print(a[0],end="")
                    # print(',',end="")
                    # print(a[1],end="")
                    # print("]",end="")
                    return a        