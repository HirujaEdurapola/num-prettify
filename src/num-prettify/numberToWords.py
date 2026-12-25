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
    Converts a number into its word representation."""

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