# print(1==1) # is equal : absolute equal 
# print(1!=2) # is inverted equal 
# print(4>2) # checks if one value is greater then another value
# print(4<2) # checks if one value is less then another value
# print(4>=4) # checks if one value is GREATER then or EQUAL
# print(4<=4) # checks if one value is LESS then or EQUAL
# print(4<4 or 4==4)

age = 199
isAddhaar = True
isVoterId = False

if age > 17:
    if isAddhaar == True:
        if isVoterId == True:
            print("You are eligbile")
        else:
            print("You are not eligible: you have no voter id")
    else:
        print("You are not eligible: you don't have adddhar")
else:
    print("You are not eligible: you don't met the minimum age")

# if age > 17:
#     print("You Are Eligible")
# elif isAddhaar == True:
#     print("You Are Eligible")
# elif isVoterId == True:
#     print("You Are Eligible")
