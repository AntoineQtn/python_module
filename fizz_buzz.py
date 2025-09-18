def fonction(nombre):
    finalTableau = []
    for number in nombre:
        if number % 3 == 0 and number % 5 == 0:
            number = "FizzBuzz"
            finalTableau.append(number)
        elif number % 5 == 0 or "5" in str(number):
            number = "buzz"
            finalTableau.append(number)
        elif number % 3 == 0 or "3" in str(number):
            number = "Fizz"
            finalTableau.append(number)


        else:
            finalTableau.append(number)

    print(finalTableau)
    return finalTableau


nombre = list(range(1, 101))
fonction(nombre)
