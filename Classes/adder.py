import re


class Adder:
    def numb_sum(self, b):
        
        nums = [int(numbers) for numbers in re.findall(r'\d+', b)]
        total = 0
        sequence = []
        
        for num in nums:
            
            if not sequence:
                sequence.append(num)
                
            elif num == sequence[-1] + 1:
                sequence.append(num)
                
            else:
                
                if len(sequence) > 1:
                    total += sum(sequence)
                sequence = [num]
                
        if len(sequence) > 1:
            total += sum(sequence)
            
        return total
    
    
a = Summer()  
print(a.numb_sum(input()))