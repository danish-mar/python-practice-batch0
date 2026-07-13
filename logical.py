is_engine_on = True 
is_handbrake_on = True
is_seatbelt_fasten = True

print(is_engine_on, type(is_engine_on))

# if is_handbrake_on == True:
#     if is_engine_on == False:
#         if is_seatbelt_fasten == False:
#             print("U can Leave the car")

# AND!! 
if is_handbrake_on == True and is_engine_on == False and is_seatbelt_fasten == False:
        print("u can leave the car")

# # OR!! 
# if is_handbrake_on == True or is_engine_on == False or is_seatbelt_fasten == False:
#         print("u can leave the car")