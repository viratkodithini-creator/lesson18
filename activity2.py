try:
    num1, num2 = eval(input("Enter two numbers, separated by a comma: "))
    result = num1 / num2
    print("Result is", result)

except ZeroDivisionError:
    print("Divion by zero is error !%!%!%")

except SystemError:
    print("Comma is missing . Enter numbers separated by comma like this 6,7")
except:
    print("WORNG INPUT%")

else:
    print("NO exceptions")
finally:
    print("Tihs will execute no matter what")