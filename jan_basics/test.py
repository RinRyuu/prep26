list = [1,2,3,4,5]
print([i for i in list if i%2==0])


data = {"name": "Bob","country":"uk"}
print(data.get("country", "unknown"))

def print_order(item, **options):
    print(f"Ordering: {item}")
    print(f"Options: {options}")

print_order("Pizza", size="Large", extra_cheese=True)


class Player():
    def __init__(self, name, score):
        self.name = name
        self.score = score


try:
    result = 10/0
except ZeroDivisionError as e:
    print("zero divisior error")
    result = 10

import math

print(math.sqrt(16))

def char_count(text):
    dic={}

    for i in text:
        if i in dic:
            dic[i] +=1
        else:
            dic[i]=1
    
    return dic
    
print(char_count("heeellow"))

print(len("27AAABCN2665A1ZT"))

