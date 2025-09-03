from array import *
array1=array('u',['G','e','e','k']);
temp=array1;
s=str(temp);
print(s);
for val in array1:
    print(val,end=" ");
print()
array1.reverse();
for val in array1:
    print(val,end=" ");
print();
s=str(array1);
print(s);
