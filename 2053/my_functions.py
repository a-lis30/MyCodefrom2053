
# This function counts how many iterations are inside of any list and returns the # of iterations
def lst_int(lst = [1,2,3,4,5]):
    for i in range(len(lst)):
        x = i + 1
    return x

# This function takes a string or a (name) as a parameter and prints a greeting message for that name
def greet(name):
    print("Hello, " + (name) + "!")

greet("Matt")

greet("Andrew")

greet("Byron")


x = lst_int()
print(x)

y = lst_int([1,2,3])
print (y)

z = lst_int([1,2,3,4,5,6,7,8,9])
print (z)