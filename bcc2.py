mylist = [" prashant", "ankush", "nishika", "namrata",46, "bhavika", 67.76,"ritik"]
print(mylist)
print(mylist[2:5])
print(mylist[:6])
print(mylist[3:])
print(mylist[::-1])
print(mylist[1:8:2])

mylist.append("farhan")
print(mylist)
mylist.insert(4,"sanskar")
print(mylist)
mylist.remove("ankush")
print(mylist)
newlist = mylist.copy()
print(newlist)

list = [[" prashant", "ankush"], ["nishika", "namrata"],[46, "bhavika"], [67.76,"ritik"]]
print(list1)
print(list1[0][0])
print(list1[0][1])
print(list1[1][0])
print(list1[2][0])
print(list1[2][1])
print(list1[3][1])

list1 = ["snajana", "ritik"]
#print(list1*2)
list2 = [1,2,3,4,5]
#print(list1+list2)
del list2[2]
print(list2)

list2.clear()
print(list2)    

name = "naina"
print(name)
myname = list(name)
print(myname) # ['n', 'a', 'i', 'n', 'a']

list3 = [43,12,88,54,1,3,54,76,23]
list3.sort() # default is ascending order(numbers) for strings(alphabetical)
print(list3) # [1, 3, 12, 23, 43, 54, 54, 76, 88]

maths= 10 
phy = 80
print(id(maths)) #if value is same then id will be same
print(id(phy))

mylist = [" prashant", "ankush", "nishika", "namrata",46, "bhavika", 67.76,"ritik"]
newllist1 = mylist
print(id(mylist)) 
print(id(newllist1)) # alising means both variables point to the same list in memory

# looping 
# two types of operators: membership operator and identity operator
# membership operator: in, not in    
# identity operator: is, is not

# for checking if a variable is pointing to the same object in memory
name = "afzal"
print("a" in name) # True
print("k" in name) # False
print("i" not in name) # True

for i in range(1,4):  
    print(i)
for i in range(1,10,2):  
    print(i)
for i in range(10,1,-2):  
    print(i)
for i in range(1,11):
    print(i*i," ",  i*2," ",  i*3," ", i*4," ", i*5," ", i*6," ", i*7," ", i*8," ", i*9," ", i*10)   
    print()
print("-----------------------------------------------------------------------------")    
for j in range(11,21):
    print(j*j," ",  j*2," ",  j*3," ", j*4," ", j*5," ", j*6," ", j*7," ", j*8," ", j*9," ", j*10)   
    print()             
        
n = int(input("enter a number: "))        
if n<0:
    print("number is negative")
elif n==0:
    print("number is zero")    
else : 
    print("number is positive")    
       
#WAP to check if the day is weekday or weekend
day = input("enter the day: ")
if day == "saturday" or "sunday":
    print("weekend")
else:
    print("weekday")
         
# wap to accept three papers marks and calculate the percentage and if percentage 
# is above 60 then student is eligble for placement, otherwise not eligible.
a = int(input("enter marks of paper 1: "))
b = int(input("enter marks of paper 2: "))  
c = int(input("enter marks of paper 3: "))
total = a+b+c
print("Total marks: ", total)
percentage = (a+b+c)/3
print("percentage: ", percentage)
if percentage >= 60:
    print("Eligible for placement")
else:
    print("Not eligible for placement")
       
 #wap find the largest number among 5 numbers      
a = int(input("number 1: "))       
b = int(input("number 2: "))       
c = int(input("number 3: "))       
d = int(input("number 4: "))       
e = int(input("number 5: "))       
if b>a and b>c and b>d and b>e:
    print("THE GREATER NUMBER IS: ",b)
if c>a and c>b and c>d and c>e:
    print("THE GREATER NUMBER IS: ",c)
if d>a and d>b and d>c and d>e:
    print("THE GREATER NUMBER IS: ",d)
if e>a and e>b and e>c and e>d:
    print("THE GREATER NUMBER IS: ",e)         
if a>b and a>c and a>d and a>e:
    print("THE GREATER NUMBER IS: ",a)       
    