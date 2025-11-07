import re


class Summer:
    def numb_sum(self, b):
        
        nums = [int(numbers) for numbers in re.findall(r'\d+', b)]
        total = 0
        sequence = []
        
        for num in range(len(nums)):
            
            if not sequence:
                sequence.append(nums[num])
                
            elif nums[num] == sequence[-1] + 1:
                sequence.append(nums[num])
                
            else:
                
                if len(sequence) > 1:
                    total += sum(sequence)
                sequence = [nums[num]]
                
        if len(sequence) > 1:
            total += sum(sequence)
            
        return total
    
    
a = Summer()  
print(a.numb_sum(input()))