data = [[1,2], [99,100], [5,10], [2,3]]
data.sort(key=lambda s:s[0])
count = 0
busy = float('-inf')
for currentMeeting in data:
    if currentMeeting [0]>= busy:
        count += 1
        busy = currentMeeting[1]
print("Sorted data is", data)
print("count", count)
