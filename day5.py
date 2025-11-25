#遍历数字列表
number=[1,2,3,4,5]
for num in number:
    print(num)

for i in range(1,6):
    print(i)

for i in range(0,10,2):
    print(i)




text="Python"
for char in text:
    print(char)
fruits=["apple","banana","cherry"]
for fruit in fruits:
    print(fruit.upper()) 

for i in range(1,6):
    for j in range(4,10):
        print(f"{i}*{j}={i*j}",end="\t")
    print()




fruits=["apple","banana","cherry"]
for index,fruit in enumerate(fruits):
    print(f"{index}:{fruit}")




current_tuition=float(input("Enter current tution fee:"))
growth_rates=0.05
for year in range(1,6):
    current_tuition*=growth_rates+1
    print(f"current tuition after {year} year(s):{current_tuition:.2f}{type(current_tuition)}{len(str(current_tuition))}")


for i in range(1,51):
    if i%2==0:
        print({f"{i}"})



for i in range(1,6):
    for j in range(1,6):
        print(f"{i}*{j}={i*j}",end="\t")
        print()

fruits=["apple","pear","grape","banana","cherry"]
for index,fruit in enumerate(fruits):
    print(f"{index}:{fruit}")




def count_vowels(s):
    vowels="aeiouAEIOU"
    count=0
    for char in s:
        if char in vowels:
            count+=1
    return count
input_string=(input("Enter a string:"))
vowels_count=count_vowels(input_string)
print(f"{vowels_count}")



def find_vowels(s):
    find_vowels=[]
    vowels="aeiouAEIOU"
    for char in s:
        if char in vowels:
            find_vowels.append(char)
    return find_vowels
input_string=input("Enter a string:")
vowels_find=find_vowels(input_string)
print(f"{vowels_find}")
