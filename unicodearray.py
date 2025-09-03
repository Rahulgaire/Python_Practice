from array import *
array1=array('u',['G','e','e','k']);
for val in array1:
    print(val);
temp=array1    
array1.reverse();
for val in array1:
    print(val);
if temp==array1:
    print("palindrone");
else:
    print("Not palindrone");

