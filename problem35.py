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

for i in range (len(x)):
      for j in range (len(x[0])):
          result[i][j] = x[i][j] + y[i][j]
for r in result:
 print(r)