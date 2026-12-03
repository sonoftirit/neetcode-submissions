class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #initilize two pointers one startin in beginning of list other one end of list
        l,r = 0, len(numbers)-1

        #run the loop since the list is sorted we are guranteed a solution
        while l < r:
        #check the total of l and r 
            total = numbers[l] + numbers[r]
        # if total is greater than target shift righ pointer to left, if less shift left pointer to right
            if total > target:
                r -= 1
            elif total < target:
                l += 1
            else: 
                return[l+1, r+1]

        