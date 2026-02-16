# Area of a Trapezium Program

print("=== Area of a Trapezium Calculator ===")

# Prompt user for input
a = float(input("Enter length of first parallel side (a): "))
b = float(input("Enter length of second parallel side (b): "))
h = float(input("Enter height (h): "))

# Calculate area
area = 0.5 * (a + b) * h

# Display result
print("The area of the trapezium is:", area)
