env = input("Enter the House of Environment")
print("The House Environment is: ", env)

if env == "prd":
    print("don't deploy on friday")
elif env == "stg":
    print("Take Backup")
elif env == "test":
    print("Test Well")
else:
    print("free to deploy anyday and anytime")

a = int(input("Enter the num 1"))
b = int(input("Enter the num 2"))

print("Addition of a&b is: ",a+b)
print("Subtraction of a&b is: ",a-b)
print("Multiplication of a&b is: ",a*b)
print("Division of a&b is: ",a/b)

