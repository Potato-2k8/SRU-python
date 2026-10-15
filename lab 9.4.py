# example-1
# import math
# import random

#print (math.sqrt(25))
#print (math.pow(2,3))
#print (math.floor(5.7))
#print (math.ceil(5.7))

# print("-"*50)
# example--2
# channels=("SMS","Email","Authentictor App")
# print(random.choice(channels))
# print(random.randint(100,200))
# print(random.uniform(0.5,3.0))

# question 1:
# import math
# ground_distance=float(input("Enter the ground distance:"))
# angle_degree=float(input("Enter the angle of elevation:"))

# radian= math.radians(angle_degree)

# altitude= ground_distance * math.tan(radian)

# line_of_sight=math.sqrt(math.pow(ground_distance,2) + math.pow(altitude,2))

# print("round off:",math.ceil(line_of_sight))                              
# print("line_of_sight:",line_of_sight)
# print("altitude:",altitude)

# Question 2:
# import random

# channels=("SMS","Email","Authentictor App")
# app=random.choice(channels)
# otp=random.randint(100000,999999)
# num=random.uniform(0.5,3.0)
# print("authenticator app:",app)
# print("OTP:",otp)
# print("time taken to send otp:",round(num,2))

# Question 3:
import math
import random
for shaft_id in range(1,6):
    print("-"*50)
    random_simulated_diameter=random.uniform(24.5,25.5)
    deviation = 25.0-random_simulated_diameter
    absolute_deviation=math.fabs(deviation)

    print(f"Shaft ID: {shaft_id}")
    print(f"Diameter: {random_simulated_diameter:.2f}")
    print(f"Deviation: {deviation:.2f}")
    print(f"Absolute deviation: {absolute_deviation:.2f}")

    if absolute_deviation > 0.3:
        print("rejected")
    else:
        print("passed")