def sum1(a,b):
    return a+b

def bin1(a):
    return bin(a)[2:]

def dex(string, numeral_system):
    return int(string, numeral_system)

def conversionToNumberSystem(number, numeral_system):
    a = ''
    while number>0:
        a += str(number%numeral_system)
        number //= numeral_system
    return a

def findDividers(number):
    dividers = []
    for i in range(1, int(number ** 0.5) + 1):
        if number % i == 0:
            dividers.append(i)
            dividers.append(number // i)
    return sorted(dividers)

def fibbsNumbers(number):
    f = [0,1]
    for i in range(number-2):
        f.append(f[i]+f[i+1])
    return f

def checkOnPrimeNumber(number):
    dividers = []
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


