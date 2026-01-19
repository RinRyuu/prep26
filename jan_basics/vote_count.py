votes = ["blue", "red", "blue", "green", "red", "blue"]
vote_count ={}

for i in votes:
    if i in vote_count:
        vote_count[i] += 1
    else:
        vote_count[i] = 1

winner = 0
victor = ""

for i in vote_count:

    if vote_count.get(i) > winner:
        winner = vote_count.get(i)
        victor = i

print(victor)