#info_1.py
#Mon, 30-Nov-2026
#Write a program that print out these three things on the console screen:
#Name
#Location
#Why you want to learn programming or coding?

def info():
    name = "Alex"
    location = "London, England"
    information = "I want to learn coding because I want to build desktop applications for various daily life tasks.\nAnd to build some space science study and research data related simulations and automations."

    # print data using 'f-string' method
    print(f"Name: {name}")
    print(f"Location: {location}")
    print(f"Why you want to learn coding or programming?\n{information}")

#Call the function
info()
