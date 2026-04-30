#calculate the area of a circle:
import math
radius=5.5
area=math.pi *radius **2
print(f"radius:{radius}")
print(f"area:{area:.2f}")
print("-"* 50)

#("Question 1: Calculate the average of 3.14, 2.718, 1.618, 0.577")
numbers = [3.14, 2.718, 1.618, 0.577]
average=sum(numbers)/len(numbers)
print(average)

#2: Convert 98.6 Fahrenheit to Celsius")
#formula:c=(f-32)*5/9

fahrenheit=98.6
celsius=(fahrenheit-32)*5/9
print(f" temperature in celcius:{celsius:.2f}")

#Calculate compound interest on $1000 at 5.5% for 3 years")
#formula:a=p(1+r)t
principle=1000
rate=0.055
time=3
amount=principle*(1+ 0.055) ** 3
interest=amount-principle
print(f"final amount:{amount}:.2f")
print(f"compound interest:{interest}:.2f")

#4: Find the hypotenuse of a right triangle with sides 3.5 and 4.2")
#formula:c=square root of a2+b2

a=3.5
b=4.2
c= math.sqrt(a**2 + b**2)
print(f"hypotenous:{c:.2f}")

#5: Calculate the volume of a sphere with radius 7.8")
#formula:v=4/3 pi r3
import math
radius=7.8
volume=(4/3)*math.pi*radius**3
print(f"volume of sphere:{volume:2f}")

# 6: Round 3.14159 to 3 decimal places"
number=3.141159
rounded=round(number,3)
print(f"Rounded value:{rounded}")

#7: Calculate the percentage: 45 out of 67")
#formula:percentage=(part/total)*100
part=45
total=67
percentage=(part/total)*100
print(f"percentage:{percentage:.2f}%")

#8: Find the square root of 23.456")
import math
number=23.456
result=math.sqrt(number)
print(f"square root:{result:.4f}")

#9: Calculate simple interest: Principal=2500, Rate=6.5%, Time=2.5 years"
#SI=p*r*t/100
principle=2500
rate=6.5
time=2.5
si=(principle* rate*time)/100
amount=principle + si
print(f"simple interest:{si:.2f}")
print(f"Total amount:{amount:.2f}")

#10: Convert 45.7 degrees to radians")
#formula:radians=degrees*pi/180
import math
degrees=45.7
radians= degrees*(math.pi/180)
print(f"radians:{radians:.3f}")