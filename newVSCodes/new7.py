teams = [5,10,50]
coaches = [5,10]

teams.sort()
coaches.sort()

i = 0  # index for teams
j = 0  # index for coaches
count = 0
while i < len(teams) and j < len(coaches):
    if coaches[j] >= teams[i]:
        print("allocated")
        i += 1
        j += 1
        count += 1
    else:
        j += 1

print("Total teams allocated:", count)
print("Remaining teams:", len(teams) - count)       
