for i in range(5):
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