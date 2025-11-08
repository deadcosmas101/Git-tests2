import re


class Usertextcounter:
    def __init__(self, user_text):
        self.user_text = user_text

    def get_len(self):
        return len(self.user_text)
      
    def get_numbs_amount(self):
        return sum(1 for numb in self.user_text if numb.isdigit())
    
    def get_words_amount(self):
        return len(re.findall(r'\b[a-zA-Z]+\b', self.user_text))
    
n = input()
a = Usertextcounter(n)

