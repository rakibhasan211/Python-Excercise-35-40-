x=[[12, 7, 3],
  [4, 5, 9],
  [7, 8, 9]]


y=[[5, 8, 1],
  [6, 7, 9],
  [4, 6, 9]]
#y[2][1] = 13


result=[[0, 0, 0],
       [0, 0, 0],
       [0, 0, 0]]

for i in range(3):
    for j in range(3):
        result[i][j] = x[i][0]*y[0][j] + x[i][1]*y[1][j] + x[i][2]*y[2][j]

for r in result:
    print(r)
