expression1 = 3 + 7 * 2
expression2 = (3 + 7) * 2

print(f"3 + 7 * 2 = {expression1}")
print(f"(3 + 7) * 2 = {expression2}")

if expression1 == 20:
    print("The original expression evaluates to 20, which is incorrect according to standard order of operations.")
else:
    print("The original expression 3 + 7 * 2 correctly evaluates to 17 due to standard order of operations (multiplication before addition).")
    print("If you intended for the sum of 3 and 7 to be multiplied by 2, you should use parentheses: (3 + 7) * 2.")
