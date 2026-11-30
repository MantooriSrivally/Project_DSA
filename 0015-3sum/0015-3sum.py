class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        
        '''for i in range(len(nums)):
            for j in range(i+1,len(nums)-1):
                for k in range(j+1,len(nums)):
                    if nums[i]+nums[j]+nums[k]==0:
                        triplet=sorted([nums[i],nums[j],nums[k]])
                        if triplet not in res:
                            res.append(triplet)
        return res'''#time limit exceeded
        res=[]
        nums.sort()
        for fixedIdx in range(len(nums)-2):
            if fixedIdx>0 and nums[fixedIdx]==nums[fixedIdx-1]:

                continue

            left,right=fixedIdx+1,len(nums)-1
            while left<right:
                currentTotal=nums[fixedIdx] + nums[left]+nums[right]
                if currentTotal==0:
                    #found triplet
                    res.append([nums[fixedIdx],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
                    while left<right and nums[right]==nums[right+1]:
                        right-=1
                elif currentTotal<0:
                    left+=1
                    #check left | right needs to moved
                else:
                    right-=1
        return res