dictionary = {
    0: "zero",
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten",
    11: "eleven",
    12: "twelve",
    13: "thirteen",
    14: "fourteen",
    15: "fifteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    19: "nineteen",
    20: "twenty",
    30: "thirty",
    40: "forty",
    50: "fifty",
    60: "sixty",
    70: "seventy",
    80: "eighty",
    90: "ninety",
}

from numpy import number

from extra import formatNumber

def toWords(number):
    """
    Converts a number into its word representation. Supports numbers up to decillions."""

    if not isinstance(number, (int, float)):
        raise ValueError("Input must be an integer or float.")
    else:
        formattedNumber = formatNumber(number)
        groups = formattedNumber.split(",")
        numGroups = len(groups)
        if numGroups == 1:
            finalNumber = units(int(groups[0]))
            return f"{finalNumber}"
        elif numGroups == 2:
            finalNumber = units(int(groups[0])) + " thousand"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1]))
            return f"{finalNumber}"
        elif numGroups == 3:
            finalNumber = units(int(groups[0])) + " million"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " thousand"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2]))
            return f"{finalNumber}"
        elif numGroups == 4:
            finalNumber = units(int(groups[0])) + " billion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " million"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " thousand"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3]))
            return f"{finalNumber}"
        elif numGroups == 5:
            finalNumber = units(int(groups[0])) + " trillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " billion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " million"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " thousand"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4]))
            return f"{finalNumber}"
        elif numGroups == 6:
            finalNumber = units(int(groups[0])) + " quadrillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " trillion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " billion"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " million"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4])) + " thousand"
            if int(groups[5]) != 0:
                finalNumber += " " + units(int(groups[5]))
            return f"{finalNumber}"
        elif numGroups == 7:
            finalNumber = units(int(groups[0])) + " quintillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " quadrillion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " trillion"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " billion"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4])) + " million"
            if int(groups[5]) != 0:
                finalNumber += " " + units(int(groups[5])) + " thousand"
            if int(groups[6]) != 0:
                finalNumber += " " + units(int(groups[6]))
            return f"{finalNumber}"
        elif numGroups == 8:
            finalNumber = units(int(groups[0])) + " sextillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " quintillion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " quadrillion"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " trillion"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4])) + " billion"
            if int(groups[5]) != 0:
                finalNumber += " " + units(int(groups[5])) + " million"
            if int(groups[6]) != 0:
                finalNumber += " " + units(int(groups[6])) + " thousand"
            if int(groups[7]) != 0:
                finalNumber += " " + units(int(groups[7]))
            return f"{finalNumber}"
        elif numGroups == 9:
            finalNumber = units(int(groups[0])) + " septillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " sextillion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " quintillion"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " quadrillion"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4])) + " trillion"
            if int(groups[5]) != 0:
                finalNumber += " " + units(int(groups[5])) + " billion"
            if int(groups[6]) != 0:
                finalNumber += " " + units(int(groups[6])) + " million"
            if int(groups[7]) != 0:
                finalNumber += " " + units(int(groups[7])) + " thousand"
            if int(groups[8]) != 0:
                finalNumber += " " + units(int(groups[8]))
            return f"{finalNumber}"
        elif numGroups == 10:
            finalNumber = units(int(groups[0])) + " octillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " septillion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " sextillion"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " quintillion"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4])) + " quadrillion"
            if int(groups[5]) != 0:
                finalNumber += " " + units(int(groups[5])) + " trillion"
            if int(groups[6]) != 0:
                finalNumber += " " + units(int(groups[6])) + " billion"
            if int(groups[7]) != 0:
                finalNumber += " " + units(int(groups[7])) + " million"
            if int(groups[8]) != 0:
                finalNumber += " " + units(int(groups[8])) + " thousand"
            if int(groups[9]) != 0:
                finalNumber += " " + units(int(groups[9]))
            return f"{finalNumber}"
        elif numGroups == 11:
            finalNumber = units(int(groups[0])) + " nonillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " octillion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " septillion"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " sextillion"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4])) + " quintillion"
            if int(groups[5]) != 0:
                finalNumber += " " + units(int(groups[5])) + " quadrillion"
            if int(groups[6]) != 0:
                finalNumber += " " + units(int(groups[6])) + " trillion"
            if int(groups[7]) != 0:
                finalNumber += " " + units(int(groups[7])) + " billion"
            if int(groups[8]) != 0:
                finalNumber += " " + units(int(groups[8])) + " million"
            if int(groups[9]) != 0:
                finalNumber += " " + units(int(groups[9])) + " thousand"
            if int(groups[10]) != 0:
                finalNumber += " " + units(int(groups[10]))
            return f"{finalNumber}"
        elif numGroups == 12:
            finalNumber = units(int(groups[0])) + " decillion"
            if int(groups[1]) != 0:
                finalNumber += " " + units(int(groups[1])) + " nonillion"
            if int(groups[2]) != 0:
                finalNumber += " " + units(int(groups[2])) + " octillion"
            if int(groups[3]) != 0:
                finalNumber += " " + units(int(groups[3])) + " septillion"
            if int(groups[4]) != 0:
                finalNumber += " " + units(int(groups[4])) + " sextillion"
            if int(groups[5]) != 0:
                finalNumber += " " + units(int(groups[5])) + " quintillion"
            if int(groups[6]) != 0:
                finalNumber += " " + units(int(groups[6])) + " quadrillion"
            if int(groups[7]) != 0:
                finalNumber += " " + units(int(groups[7])) + " trillion"
            if int(groups[8]) != 0:
                finalNumber += " " + units(int(groups[8])) + " billion"
            if int(groups[9]) != 0:
                finalNumber += " " + units(int(groups[9])) + " million"
            if int(groups[10]) != 0:
                finalNumber += " " + units(int(groups[10])) + " thousand"
            if int(groups[11]) != 0:
                finalNumber += " " + units(int(groups[11]))
            return f"{finalNumber}"
        elif numGroups > 12:
            raise ValueError("Number is too large to convert to words.")

def units(number):
    if number in dictionary:
        return dictionary[number]
    else:

        if number < 100:
            tens = number // 10 * 10
            ones = number % 10
            return dictionary[tens] + " " + dictionary[ones]
        else:
            hundreds = number // 100
            remainder = number % 100
            if remainder == 0:
                return dictionary[hundreds] + " hundred"
            else:
                return dictionary[hundreds] + " hundred " + units(remainder)

testCases = [0, 5, 9, 18, 23, 45, 67, 89, 100, 123, 456, 789, 1000, 1234, 5678, 91011, 123456, 789012, 3456789, 12345678, 987654321]
for testCase in testCases:
    print(f"{testCase} -> {toWords(testCase)}")