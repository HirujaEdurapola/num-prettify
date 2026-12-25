def noRoundingPrettify(number):
    """ Prettifies a number without rounding off the last digits."""
    return prettify(number, roundOff=False)

def noZeroesPrettify(number):
    """ Prettifies a number without trailing zeroes."""
    return prettify(number, zeroes=False)

def prettify(number, roundOff=True, zeroes=True):
    """
    Prettifies a number by converting it into a more readable format with suffixes like K, M, B, and T. It also allows for rounding off and removing trailing zeroes.
    Args:
        number (int or float): The number to prettify. (1345 -> 1.3K, 2000 -> 2.0K) | Required
        roundOff (bool): Whether to round off the number. (1345 -> 1.345K) | Not Required, default is True
        zeroes (bool): Whether to remove trailing zeroes. (2000 -> 2K) | Not Required, default is True
    """

    if not isinstance(number, (int, float)):
        raise ValueError("Input must be an integer or float.")

    else:
        numberString = str(number)
        length = len(numberString)

        if length <= 3:
            return numberString
        else:
            # Split the number into groups of three digits from the right
            groups = []
            while length > 3:
                groups.append(numberString[length - 3:length])
                length -= 3
            groups.append(numberString[0:length])
            numPlaces = len(groups)

            groupNum = numPlaces - 1
            decimalNum = numPlaces - 2

            lastDigit = calculateLastDigit(groups[decimalNum], roundOff, zeroes)

            if numPlaces == 2:        
                return str(groups[groupNum]) + str(lastDigit) + "K"
            elif numPlaces == 3:
                return str(groups[groupNum ]) + str(lastDigit) + "M"
            elif numPlaces == 4:
                return str(groups[groupNum]) + str(lastDigit) + "B"
            elif numPlaces == 5:
                return str(groups[groupNum]) + str(lastDigit) + "T"
            else:
                raise ValueError("Number is too large to prettify.")

def calculateLastDigit(number, roundOff, zeroes):
    if roundOff:
        lastGroup = int(number) // 100
        finalDigit = round(lastGroup)
    else:
        finalDigit = number

    isZero = finalDigit == 0


    if not zeroes and isZero:
        finalDigit = ""

    else:
        finalDigit = "." + str(finalDigit)

    return finalDigit

testCases = [100, 1000, 1500, 102300, 25570000, 199799, 353540000, 10004560000, 48955021670000]
nonRoundedTestCases = [100, 1000, 1500, 102300, 25570000, 199799, 353040000, 1794560000, 49550216790000]
zeroesTestCases = [100, 1000, 1500, 102300, 25570000, 199799, 353040000, 1794560000, 49550216790000]

for testCase in testCases:
    print(f"{testCase} -> {prettify(testCase)}")

for testCase in nonRoundedTestCases:
    print(f"{testCase} -> {noRoundingPrettify(testCase)}")

for testCase in zeroesTestCases:
    print(f"{testCase} -> {noZeroesPrettify(testCase)}")
