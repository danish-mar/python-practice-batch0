your_name = input("enter your name:")
if your_name == "gaurang":
    print("forgotten my revenge")
    exit(0)
father_name = input("enter your father name: ")
DOB = input("enter your DOB:")
school_name = input("enter your school's name:")
address = input("enter your address:")
age = int(input("enter your age:"))
#print(your_name + "" + DOB + "" + school_name + "" + father_name + "" + address + "" + age)
print("---------------")

if age >= 12:
    print("admission succesful broooooo")

    print(f"Name : {your_name} \n Father's Name : {father_name} \n Date of Birth : {DOB} \n School Name : {school_name} \n Address : {address} \n Age : {age}")
else:
    print("sorry bro you are child")