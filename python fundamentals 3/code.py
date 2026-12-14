# STRINGS

word = "Siddhesh"
word1 = "Sathe"

print(len(word)) #length
print(len(word1))
print(word + " " + word1 ) #concatination
print(word[3+1])


# Slicing
print(word[2:len(word)])

#string formatting
a = 15
b=30
sum = a+b
mul = a*b
print("Sum of a & b is {}".format(sum))
print(f'Multiplication of {a} & {b} is {mul}')

#LIST

marks = [90,89,96,79,67]

print(marks[3])
marks[3] = 80
print(marks[2:4]) #slicing on list
print(marks)

#Function on list
nums = [1,2,3]

nums.append(4)
print(nums)

nums.insert(2,10)
print(nums)

nums.sort()#ascending by default
print(nums)

# nums.sort(reverse=True)#decending
# print(nums)

nums.reverse()
print(nums)

#LOOPs ,for loop is mainly used in list
numbers = [1,2,3,10,4,5]
x = 10
idx = 0

for val in numbers:
    if(val == x):
        print(f"{x} found at index {idx}")
        break
    idx += 1