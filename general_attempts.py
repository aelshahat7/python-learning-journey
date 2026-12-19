values = (0, 1, 2)

if any(values):

  my_var = 0 #Gives zero 

my_list = [True, 1,  1, ["A", "B"], 10.5, my_var] #contain zero

if all(my_list[:4]) or all(my_list[:6]) or all(my_list[:]):

  print("Good") 

else:

  print("Bad")
  
# print Good

print(50*"#")

n = 20

l = list(range(n))
print(sum(l))

if round(sum(l) / n) == max(0, 3, 10, 2, -100, -23, 9): #max 10

  print("Good")

# Output => Good

print(50*"#")

# my_all
def my_all(number):
    for num in number :
        if not num:
            return False 
    return True
    
print(my_all([1, 2, 3])) # True
print(my_all([1, 2, 3, []])) # False

# my_any
def my_any(*number):
    for num in number :
        if num:
            return True
    return False
print(my_any([0, 1, [], False])) # True
print(my_any([(), 0, False])) # False

# my_min
print(my_min([10, 100, -20, -100, 50])) # -100
print(my_min((10, 100, -20, -100, 50))) # -100

# my_max
print(my_max([10, 100, -20, -100, 50, 700])) # 700
print(my_max((10, 100, -20, -100, 50, 700))) # 700