def anagram():
    s = "ccar"
    t = "rccc"
    counter={}

    if len(s) == len(t):
        main_s = s
    else:
        return False

    for i in main_s:
        if i in counter:
            counter[i] += 1
        else:
            counter[i] = 1

    for i in t:
        if i in counter:
            counter[i] -= 1
            if counter[i] < 0:
                return False
        else:
            return False
    
    return True
        
    


print(anagram())