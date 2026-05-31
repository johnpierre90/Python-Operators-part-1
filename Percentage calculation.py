#Take marks as input from user
print("Enter marks obtained in 4 subjects: ")
math = int(input("Math: "))
english = int(input("English: "))
science = int(input("Science: "))
hindi = int(input("Hindi: "))

#Lets calculate the percentage of marks
sum = math + english + science + hindi
print("sum of math,english,science and hindi is: ", sum)
print("Average of the 4 subjects is :", sum / 4)
perc = (sum / 400) * 100

print(end="Percentage Mark = ")
print(perc)