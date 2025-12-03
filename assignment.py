velocity = "a"
force = "b"
area = "c"
pressure = "d"
power = "e"

print("a=velocity"
      "b=force"
      "c=area"
      "d=pressure"
      "e=power")
user = input("Enter what physics topic to solve: ")
if user == velocity:
    distance = int(input("enter distance: "))
    time = int(input("enter time: "))
    velocity = distance / time
    print(velocity)
elif user == force:
    mass = int(input("enter mass: "))
    acceleration = int(input("enter acceleration: "))
    force = mass * acceleration
    print(force)
elif user == area:
    length = int(input("enter length: "))
    width = float(input("enter width: "))
    height = float(input("enter height: "))
    area = length * width * height
    print(area)
elif user == pressure:
    force = int(input("enter force: "))
    area = int(input("enter area: "))
    pressure = force / area
    print(pressure)
elif user == power:
    workdone = int(input("enter workdone: "))
    time = int(input("enter time: "))
    power = workdone / time
    print(power)
print("thank you for participating")



