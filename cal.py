#enters user inputs
user_input1 = float(input("Enter the first number: ")) #convert to float
user_input2 = float(input("Enter the second number: "))
operator = input("Enter the operator (+, -, *, /, %): ").strip() #remove all spaces

#performs the calculation based on the operator
result_add = (operator == "+") * (user_input1 + user_input2)
result_subtract = (operator == "-") * (user_input1 - user_input2)
result_multiply = (operator == "*") * (user_input1 * user_input2)
result_divide = (operator == "/") * (user_input1 / user_input2 )
result_modulus = (operator == "%") * (user_input1 % user_input2)

#calculates the result based on the operator
result = result_add + result_subtract + result_multiply + result_divide + result_modulus

# time to display the result
print("The result is: ", result)
