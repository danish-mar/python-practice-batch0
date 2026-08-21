age = 24
military_test = True
physicaly_fit = True
fighting_abt = True

if age >= 18:
    if military_test == True:
        if physicaly_fit == True:
            if fighting_abt == True:
                print("You are eligible as soldeir")
            else:
                print("first learn fighting skills")
        else:
            print("first improve your fitness")
    else:
        print("pass military test")
else:
    print("try later your age does'nt met bro")