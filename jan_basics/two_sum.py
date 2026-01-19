num = [2, 7, 11, 15]
target = 9

def two_sum(num, target):
    checker = {}
    for i in range(len(num)):
        goal = target-num[i]
        if goal in checker:
            return f"{checker[goal]} , {i}"
        else:
            checker[num[i]] = i
            print(checker)
        
        



print(two_sum(num, target))