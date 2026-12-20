answer = input("What is your answer? ")
if answer.lower() == "yes":
    print("You answered yes!")
    print("Thank you for your response.")
    print("Goodbye!")

num1, num2, num3 = int(input("Enter first number: ")), int(input("Enter second number: ")), int(input("Enter third number: "))
counter = 0
if num1 % 2 == 0:
    counter += 1
if num2 % 2 == 0:
    counter += 1
if num3 % 2 == 0:
    counter += 1
print(f"You entered {counter} even numbers.")
print('You entered', counter, 'even numbers.')


age = int(input('How old are u?'))
grade = int(input('class:'))
if age >= 12 and grade >= 7:
    print('доступ разрешен!')
else:
    print('доступ запрещен!')