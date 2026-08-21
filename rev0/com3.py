age = 24
military_test = True
physicaly_fit = True
fighting_abt = True

# all conditions must be true

if age >= 18 and military_test == True and physicaly_fit == True and fighting_abt == True:
    print("Elegible as a soldier")
else:
    print(f"You are not eligible: the following conditions not met \n Age : {age} \n Physically fit {physicaly_fit}")