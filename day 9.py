a = "1"
# a = 1
b = "2"
# b = 2  
print(int(a)+int(b))
c = "9"
d = 7
print(int(c)+d)
string = "15"
number = 7
string_number=int(string) #throws an error if the string is not valid integar 
sum = number + string_number
print("the sum of both the numbers is : ", sum)
e = 1.9
f = 8
print(e+f)
# python automatically converts g to float 
g = 7
print(type(g))
# python automatically converts h to float 
h = 3.0
print(type(h))
# python automatically converts i to float as it is a float adddition
i = g + h 
print(i)
print(type(i))