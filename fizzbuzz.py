# fizzbuzz.py

def fizzbuzz(n):
    result = ""

    if n % 3 == 0:
        result += "Fizz"
    if n % 5 == 0:
        result += "Buzz"

    if result == "":
        return str(n)
    return result

