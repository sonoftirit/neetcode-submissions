class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        #sort the array first 
        nums.sort()

        for i in range(len(nums)):
            # if i is not the first value and i is the same as previous 
            if i != 0 and nums[i] == nums[i-1]:
                continue

            l = i +1       #initialize left pointer after i
            r = len(nums) -1   #initiailize right pointer to the end 
            
            #move pointers based on the total 
            while l < r:
                total = nums[i] + nums[l] + nums[r]  #find total 
                if total > 0:
                    r -= 1
                elif total < 0:
                    l += 1
                else:
                    result.append([nums[i], nums[l], nums[r]])
                    l +=1     #continue looking for more triplets 
                    while l<r and nums[l] == nums[l-1]:    
                        l+=1   # make sure we look at not the same l 
        
        return result






#. sorted array 
#. [-4, -1, -1, 0, 1, 2]
#.  i    l            r  

#n total = -4 + -1 + 2 = -3 

        