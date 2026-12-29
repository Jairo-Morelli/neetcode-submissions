class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence = set(nums) # space complexity : O(n) removes duplicates here 
        resDic = {} # space complexity: O(n)

        i = 0
        for num in sequence:
            currentNum = num
            if currentNum not in resDic:
                tempList = []
                tempList.append(currentNum)
                if currentNum + 1 in sequence:
                    while currentNum + 1 in sequence:
                        resDic[currentNum] = tempList 
                        tempList.append(currentNum+1)
                        currentNum+=1 
                elif currentNum + 1 not in sequence:
                    resDic[currentNum] = tempList 
                
            elif currentNum in resDic:
                pass
                

            i+=1 
        
        
        maxVal = 0 
        for v in resDic.values():
            if maxVal < len(v): 
                maxVal = len(v)
        
        return maxVal


        