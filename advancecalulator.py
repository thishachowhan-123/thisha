def add(*numbers):
    return sum(numbers)

def subtract(*numbers):

    result = numbers[0]

    for num in numbers[1:]:
        result -= num

    return result

def multiply(*numbers):

    result = 1

    for num in numbers:
        result *= num

    return result

def divide(*numbers):

    result = numbers[0]

    for num in numbers[1:]:

        if num != 0:
            result /= num

        else:
            return "Cannot divide by zero"

    return result


print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice: ")

numbers = list(map(float, input("Enter numbers separated by space: ").split()))

if choice == '1':
    print("Result:", add(*numbers))

elif choice == '2':
    print("Result:", subtract(*numbers))

elif choice == '3':
    print("Result:", multiply(*numbers))

elif choice == '4':
    print("Result:", divide(*numbers))

else:
    print("Invalid choice")