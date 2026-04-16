
# Print Hello World!
print("Hello World!")

'''
this is like /*
comment line 
*/
'''

x = 100
y = 5.5
x = "hello"
print(x)

x = 100+1
x = 100/10
print (int (x))
print (x)
x = 100//10 # like int (x)
print (x)
x = 101%10
print (x)

min_val = min([1,2,3,4,5])
print (min_val)

x = 2**4 #Like getting 2^4
x = pow(2,5) #Like getting 2^5

if x > 10: #Normal if statement
    x = 5
    y = 10

if x > 10 and y < 5: #If statement with conditional AND
    print("x greater than 10")
    y = 10

if x > 10 or y == 10: #If statement with conditional OR
    print("10")

if x < 0: #If, Else If, Else
    x = 0
elif x > 10:
    x = 0
else:
    x = 100


lst = [1,2,3,4,5]
#Like for(int i = 0; i < 5; i++)
for i in range(5): 
    print(i)

 #Like for(int i = 1; i < 5; i + 2) basically start at 1 and increment by 2

for i in range(len(lst)-1, -1, -1):
    print(i, lst[i])

for i, num in enumerate(lst):
    print (i, num)

for val in lst:
    print(val)

num = 0
while num < 10:
    print(num)
    num += 1 #Like num++

def hello():
    print("Hello World!")
hello()

def greeting(name = "Alice"):
    print("Hello", name)
greeting("Bob")
greeting()


demo="kathleen's email address is"
email="kathleen@gmail.com"
slice = email[0:8]

for c in demo:
    print (c)
last_char=email[-1]
print(last_char)
print(slice)