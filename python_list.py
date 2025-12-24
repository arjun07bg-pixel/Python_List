# 1.Create a list of 5 integers.
# a = [1, 2, 3, 4, 5, 6]
# print(a)

# a = [1, 2, 3, 4, 5, 6]
# print(len(a))



# 2.Print all elements of a list one by one.
# a = [10, 20, 30, 40, 50, 60]
# for i in a:
#     print(i)

# a = [10.2, 33.4, 23.3, 23.0, 34.3]
# for i in a:
#     print(i)

# fruits = ['apple', 'orange', 'banana','mango']
# for i in fruits:
#     print(i)

# 3.Find the length of a list.
# a = [1, 2, 3, 4, 5, 6, 7, 8]
# print(len(a))

# a = [423, 32, 32, 23, 332]
# print(len(a))

# 4.Access the first and last element of a list.
# a = [1, 2, 3, 4, 5, 7, 8]
# print(a[0])
# print(a[6])

# a = [2, 4, 2, 42, 43, 32, 422, 422]
# print(a[0])
# print(a[5])

# 5.Change the value of the second element in a list.
# a = [10, 20, 30, 40, 50, 10]
# a[3]=35
# print(a)

# a = [1, 3, 5, 9, 13, 15]
# a[3]=7
# print(a)


# fruits = ['apple', 'orange', 'banana', 'mango']
# fruits.append('pineapple')
# print(fruits)

# names = ['arjun', 'arvind', 'ayyppan']
# names.append('narayanan')
# print(names)

# fruits = ['apple', 'orange', 'banana', 'mango']
# fruits.insert(3, 'graps')
# print(fruits)

# names = ['arvind', 'ayyappan', 'narayanan', 'ragul']
# names.insert(0, 'arjun')
# print(names)

# numbers = [10, 15, 22, 33, 40, 55]

# for n in numbers:
#     if n % 2 == 0:
#         print(n, "is even")
#     else:
#         print(n, "is odd")


# a = [10, 20, 15, -6, 90, 40]

# for i in a:
#     if i % 2 == 0:
#         print("Even")
#     else:
#         print("Odd")    

# fruits = ['apple', 'orange', 'banana', 'mango']
# fruits.remove('orange')
# print(fruits)

# 6.Add a new element to the end of a list.
# a = [10, 20, 30, 40, 50, 60, 70, 80, 90]
# a.append(100)
# print(a)

# 7.Insert an element at index 2.
# a = [10, 30, 40, 50, 60, 70, 80]
# a.insert(1, 20)
# print(a)

# 8. Remove an element from a list using
# a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
# a.remove(11)
# print(a) 

# 9. Delete an element using pop().
# a = [10, 20, 30, 40, 50, 60]
# a.pop(3)
# print(a)

# fruits = ['apple', 'orange', 'banana', 'mango']
# fruits.pop(2)   # removes element at index 2 ('banana')
# print(fruits)

# 10.Delete all elements in a list using clear().
# a = [10, 20, 30, 40, 50, 60, 70, 80]
# a.clear()
# print(a)

# 11.Check if a number is present in a list or not.
# a = [20, 40, 30, 50, 24, 50, 100]
# n = 90
# if n in a:
#     print("Number is present in list")
# else:
#     print("Number is not present in list")  

# 12.Count how many times a value appears in a list. ethul la 432 ethana thadava vanth irukku nu pakkanum
# n = [20, 49, 43, 432, 432, 532, 542, 441]
# c = n.count(432)
# print("432 appears", c, "times")

# n = [20, 40, 20, 93, 23, 54, 40, 20]
# c = n.count(20)
# print("20 appears", c, "times")


# n = [20, 40, 20, 93, 23, 54, 40, 20]
# c = n.count(40)
# print("40 appears", c, "times")


# n = [394, 502, 9493, 2940, 3943, 4092, 4932]
# c = n.count(502)
# print("502 appears", c, "times")

# 12.Find the index of a given element.


# numbers = [10, 20, 30, 40, 50]
# n = 30

# index_value = numbers.index(n)
# print("Index of", n, "is", index_value)


# num = [20, 20, 40, 33, 55, 44]
# n = 44
# index_value = num.index(n)
# print("Index of", n, "is", index_value)

# num = [1, 2, 3, 4, 5, 6, 7, 8]  entha edathu la array la story ayurukku antha value
# n = 8
# index_value = num.index(n)
# print("Index of", n, "is", index_value)


# 14.Sort a list in ascending order.
# x = ["Nagaarjun"]


# numbers = [40, 10, 50, 20, 30]
# numbers.sort()
# print("Sorted list:", numbers)

# n =["Nagaarjun B G"]
# n.sort()
# print("Sorted list", n)


# n = ["Nagaarjun B G"]
# n.sort()
# print("Sorted list", n)


# def gcd (a, b):
# for i in range(1,a+1):
#     if a%i==0 and b%i==0:
#         gcd=i
# print(gcd)


# a = int(input("Enter a value="))
# b = int(input("Enter b value="))
# for i in range(1,a+1):
#     if a%i == 0 and b%i == 0:
#         gcd = i 
# print(gcd)


# reversed = "Arjun"
# reversed(reversed[::-1])
# print(reversed)

# name = "Arjun"
# for i in range(len(name)-1,-1,-1):
#     print(name[i])

# name = "Arjun"
# print(name[0])

# for i in range(11):
#     print(i)

# for i in range(1, 11, 1):
#     print(i)

# for i in range(5, 20, 5):
#     print(i)

# name = "Ronaldo"
# for i in range(len(name)):
#     print(name[i])


# name = "Ronaldo"
# for i in range(1, len(name), 2):
#     print(name[i])

# name = "Ronaldo"
# for i in range(len(name)):
#     print(name[i+1])


# name = "Ronaldo"
# for i in range(len(name)):
#     print(name[i+1])


# name = "Ronaldo"
# print(name[8])
# for i in range(0, 7):
#     print(name[i+1])

# name = [1,3,4,4,5,67,7,5,3,3,4]
# for i in range(len(name)):
#     if i % 2 == 1:
#         print(i)

# name = [1,3,4,4,5,67,7,5,3,3,4]
# count = 0
# for i in range(len(name)):
#     if i % 2 == 1:
#         count = count + 1
# print(count)

# name = [1,34,4,5,3,43,32, 44,99,98]
# count = 0
# for i in range(len(name)):
#     if i % 2 == 0:
#         count = count + 1
# print(count)

# num = [1, 2, 3, 4, 5, 6, 324, 234,2134]
# for i in range(len(num)-1,-1,-1):
#     print(num[i])

# num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for i in range(len(num)-1,-1,-1):
#     print(num[i])


# num = [23,45,34,4543,789,7890]
# max = 0
# for i in num:
#     max = i
# print(max)



# j = int(input("Enter the number: "))
# s = 0
# n = j
# while j > 0:
#     r = j % 10
#     s = s + r*r*r
#     j = j // 10
# if n == s:
#     print("Armstrong number")
# else:
#     print("Not an Armstrong number")

# Find the big(maximum) List
# L = [4, 5, 2, 9, 50]
# max(L)
# a = max(L)
# print(a)

# Find the Minimum list
# L = [4, 20, 12, 34, 33]
# min(L)
# a = min(L)
# print(a)

# Sum of all elements
# n = [1, 2, 3]
# count = 0
# for i in range(len(n)):
#     count = count + i
# print(count)

# n = [1, 2, 3, 4, 5,6]
# sum = 0
# for i in range(len(n)+1):
#     sum = sum + i
# print(sum)

# n = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# sum = 0
# for i in range(len(n)+1):
#     sum = sum + i
# print(sum)

    # intha sum vera method

# def total(l):
#     return sum(l)
# print(total([1,2,3]))

# def add(n):
#     return add(n)
# print(add([10,20]))

# def sum(l):
#     return sum(l)
# print(sum([20, 30, 40, 50]))

# def sum(n):
#     return sum(n)
# print(sum([10,20]))

# text = "success"
# letter_count = {}

# for i in text:
#     if i == " ":
#         continue
#     if i in letter_count:
#         letter_count[i] = letter_count[i] + 1
#     else:
#         letter_count[i] = 1
# print("Letter count: ")
# for char,count in letter_count.items():
#     print(f"{char} -> {count}")


# na oru number kodutha antha number list eththana thada va vanthirukku num check pandrom
# l = [2,4,5,44,2,2]
# l.count(2)
# a = l.count(2)
# print(a)

# list of number reversed 
# l = [1, 2, 3, 3, 6, 2, 3]
# z = l[::-1]
# print(z)

# ithu la orunumber 2 times vantha athu one time convert pannikkum
# l = [1,2,3,4,5,5]
# res = list(set(l))
# print(res)

    # vera method

# l = [1,2,2,3]
# res = []
# for i in l:
#     if i not in res:
#         res.append(i)
# print(res)

# n = [1,2]
# n1 = [3,4]
# n.extend(n1)
# print(n)


