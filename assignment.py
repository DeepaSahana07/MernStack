# Input the number of days
num_days = int(input("Enter the number of days: "))
# Input the daily temperatures
temperatures = []
print("Enter the temperatures:")
for _ in range(num_days):
    temp = float(input())
    temperatures.append(temp)
# Initialize variables for calculations
highest_temp = float('-inf')
lowest_temp = float('inf')
total = 0
# Calculate highest, lowest, and total temperatures using a loop
for temp in temperatures:
    if temp > highest_temp:
        highest_temp = temp
    if temp < lowest_temp:
        lowest_temp = temp
    total += temp
# Calculate the average temperature
average_temp = total / num_days
# Output the results
print(f"Highest Temperature: {highest_temp}")
print(f"Lowest Temperature: {lowest_temp}")
print(f"Average Temperature: {average_temp:.2f}")