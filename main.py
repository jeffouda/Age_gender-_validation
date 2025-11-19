def control_flow(value):
    if value:
        # if the value is truthy
        print("yep!")
    else:
        # if the value is falsy
        print("nope")


control_flow(True)
control_flow([])

age = 1


def baby(age):
    if age < 2:
        print("baby")
    else:
        print("is not a baby")


baby(1)
baby(11)

is_active = False
user = "is active" if is_active else 'not active'
print(user)


def divide(num1, num2):
    try:
        quotient = num1/num2
        print(quotient)
    except ZeroDivisionError:
        print("An error occurred")


divide(10, 0)

try:
    x = 10 / 0
except ZeroDivisionError:
    print("Value error happened!")
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        