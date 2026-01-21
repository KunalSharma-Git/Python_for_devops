#num = int(input("Enter the number you want the table for"))

#name = input("Enter the name of your classmate")
#print(f"Hello Dost, {name}")

#for k in range(1,11):
    #print(f" {num} * {k} = {num*k}")

#pandat = "kunal"

#while pandat == "kunal":
    #print("pandatjicloud")
    #break


choice = input("Enter the choice (press q to quit):")

while choice != "q":
    num = int(input("Enter the number you want the table for"))
    
    for k in range(1,11):
        print(f" {num} * {k} = {num*k}")
    choice = input("Enter the choice (press q to quit):")



