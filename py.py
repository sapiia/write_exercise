arr2D = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

sum = 0
arr = []
for row in range(len(arr2D)):
    for col in range(len(arr2D[row])):
        sum += arr2D[row][col]
    arr.append(sum)
    sum = 0
print(arr)