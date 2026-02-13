print("Hello Crazyyyyy")
print("Lets Strat coding ✌️😊")
try:
    sum=2/0
except Exception:
    print("FAHHHHH😎")



numbers = [1, 2, 3, 0, "hi", 5]

for num in numbers:
    try:
        result = 10 / num
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("Error: Division by zero!😉")
    except Exception as e:
        print("Unknown Error:😏", e)
    finally:
       print("thank you 🤩")    




def validateAge(age):
    if age<18:
        raise Exception("Invaliddd AGE")
    else:
        print("Adult 😒")

age=int(input("Enter ur age 🤔 im doubtfull 🤔\n"))
try:
    validateAge(age)
except Exception as e:
    print("UUU CRAZYYYY PERSONNN🫤\t",e)

class LessAgeException(Exception):
    pas



