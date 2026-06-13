import os

# Function with argument
def shutdown(choice):
    
    if choice == "yes":
        os.system("shutdown /s /t 5")
        print("Computer will shut down in 5 seconds")

    else:
        print("Shutdown ")

# User input
answer = input("Do you want to shut down? (yes/no): ")

# Calling function with argument
shutdown(answer)