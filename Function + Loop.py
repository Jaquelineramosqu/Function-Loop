#TASK 1 – Function + Loop
#Write a function that prints numbers from n down to 1 using a loop.
def print_number_down(n):
    for i in range (n, 0, -1):
        print(i)
print_number_down(10)
#TASK 2 – Function Return
#Write a function that returns True if a number is even, otherwise False.
def is_even(n):
    if n%2 ==0:
        return True
    else:
        return False
is_even(11)
#TASK 3 – While Loop Logic
#Ask numbers until a negative number is entered, return count.
def count_until_negative():
    count=0
    while True:
        num=int(input("Enter a number(negative to stop): "))
        if num>=0:
            count+=1
        else:
            print("Negative number entered, stopping.")
            break
    return print(f"Count: {count}")
count_until_negative()   
#TASK 4 – For Loop Algorithm
#Print all numbers between 1 and 100 divisible by 7.
def divisible_by_seven():
    for i in range(1,101):
        if i%7==0:
            print(i)
divisible_by_seven()
#TASK 5 – Conditional Function
#Print Pass if score >= 50 otherwise Fail.
def check_pass(score):
    if score>=50:
        print("Pass")
    else:
        print("Fail")
check_pass(45)
#TASK 6 – List Processing
#Return the largest number in a list without using max().
def largest_in_list(lst):
    largest=lst[0]
    for num in lst:
       if num>largest:
            largest=num
    return largest
print(largest_in_list([3,5,7,2,8,6]))
#TASK 7 – List Comprehension
#Return numbers between 1 and 100 divisible by 3.
def divisible_by_three():
    for i in range(1,101):
        if i%3==0:
            print(i)
divisible_by_three()
#TASK 8 – Nested Loop
#Print a rectangle of stars using rows and columns.
def print_rectangle(i, j):
    for i in range(i):
        for j in range(j):
            print("*", end=" ")
        print()
print_rectangle(4, 5)
#TASK 9 – Matrix Algorithm
#Build a matrix with sequential numbers.
def build_matrix(row,column):
    matrix=[]
    num=1
    for i in range(row):
        row=[]
        for j in range(column):
            row.append(num)
            num+=1
        matrix.append(row)
    return matrix
build_matrix(3,4)
#TASK 10 – String Algorithm
#Count how many words are in a sentence.
def count_word(sentence):
    word= sentence.split()
    return len(word)
print(count_word("This is a sample sentence for counting words."))
#TASK 11 – Dictionary Creation
#Convert two lists into a dictionary.
def lists_to_dict(keys, values):
    result={}
    for i in range(len(keys)):
        result[keys[i]]=values[i]
    return result
print(lists_to_dict(['a','b','c'], [1,2,3]))
#TASK 12 – Dictionary Loop
#Print dictionary values greater than 10.
def print_values_greater_than_ten(d):
    for key, value in d.items():
        if value>10:
            print(f"{key}: {value}")
print_values_greater_than_ten({'x':5, 'y':15, 'z':25})
#TASK 13 – Algorithm Logic
#Calculate average of a list.
def calculate_average(lst):
    total=sum(lst)
    average= total/len(lst)
    return print(F"Average: {average}")
calculate_average([10,15,22,30])
#TASK 14 – Input Validation
#Ask for password until correct.
def ask_password(correct_password):
    count=0
    while True:
        count+=1
        print(f"Attempts: {count}")
        password=input("Enter password: ")
        if password==correct_password:
            print("Access granted.")
            break
        else:
            print("Incorrect password, try again.")
ask_password("secret123")
#TASK 15 – Mixed Types
#Count how many strings exist in a list.
def count_strings(lst):
    count=0
    for item in lst:
        if item is str:
            count+=1
            return print(f"String count: {count}")
count_strings([1, 'hello', 3.5, 'world', True, 'python'])
#TASK 16 – Nested Lists
#Sum all numbers inside list of lists.
def sum_nested_lists(nested_lst):
    total=0
    for sublist in nested_lst:
        for num in sublist:
            total+=num
    return total
print(sum_nested_lists([[1,2,3],[4,5],[6]]))
#TASK 17 – Filter Function
#Remove negative numbers from a list.
def remove_negatives(lst):
    return[num for num in lst if num>=0]
#TASK 18 – Pattern Generator
#print a right-aligned triangle.
def right_aligned_triangle(n):
    for i in range (1, n+1):
        print(" "*(n-i) + "*"*i)
right_aligned_triangle(5)
#TASK 19 – Dictionary Comprehension
 #Create dictionary of numbers and their cubes.
def cubes_dict(n):
    return {i: i**3 for i in range(1, n+1)}
print(cubes_dict(5))
#TASK 20 – Final Challenge
#Program with 3 functions managing employee salaries.,
def average_salary(salaries):
    total=sum(salaries)
    average=total/len(salaries)
    return average
def highest_salary(salaries):
    highest=max(salaries)
    return highest
def salary_report(salaries):
    avg=average_salary(salaries)
    high=highest_salary(salaries)
    print(f"Average Salary: {avg}")
    print(f"Highest Salary: {high}")