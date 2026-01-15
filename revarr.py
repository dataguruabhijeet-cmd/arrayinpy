#reverse an array 
print(5+5)
from array import * 
val = array( 'i',[ 5,4,7,9,4,2])
for i in range (0,len(val)):
    print(val[i], end = " aur ")

print('\n')  
val.reverse()
val.insert(2,100)
val.append(300)
val[3] = 400
val = val[::-1]
for i in range (0,len(val)):
    print (val[i],end=' ')
    