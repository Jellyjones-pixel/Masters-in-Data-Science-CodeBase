# Average Calculator Algorithm
# This program calculates the average of a set of numbers entered by the user

# Initialize variables
total_sum = 0
count = 0

# Ask the user how many numbers they want to enter
n = int(input("Enter the number of values: "))

# Loop to input numbers and calculate sum
for i in range(n):
    number = float(input(f"Enter number {i + 1}: "))
    total_sum += number
    count += 1

# Calculate and display the average
if count > 0:
    average = total_sum / count
    print("The average is:", average)
else:
    print("No numbers were entered.")