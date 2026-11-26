# hello_to_rover.py
# Thu, 26-11-2026
# Write a basic Python program to say Hi! to Mars rover and wish him a happy birthday.

def hello_rover():
    rover_name = "Mars Rover" # String type
    age = 12 # Number or Integer type
    str1 = "Happy Birthday" # String type

    print ("Hi, "+rover_name+"!")
    # print ("You are",age,"years old.")
    print ("You are "+str(age)+" years old.") # Type casting the number --> string
    print ("Wishing you a very "+str1+"!")

# Call the function
hello_rover()
