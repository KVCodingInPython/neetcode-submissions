class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        i = 0
        while i < len(temperatures):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                popped_idx = stack.pop()
                diff = i - popped_idx
                result[popped_idx] = diff
            
            stack.append(i)
            
            i += 1


     
        
        return result
            

            
        



            



                


            
