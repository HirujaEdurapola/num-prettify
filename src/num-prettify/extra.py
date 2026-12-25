from general import prettify

def prettifyWithWords(number, roundOff=True, zeroes=True):
    """ Prettifies a number by converting it into a more readable format with suffixes like K, M, B, and T. It also allows for rounding off and removing trailing zeroes.
    Args:
        number (int or float): The number to prettify. (1345 -> 1.3K, 2000 -> 2.0 Thousand) | Required
        roundOff (bool): Whether to round off the number. (1345 -> 1.345 Thousand) | Not Required, default is True
        zeroes (bool): Whether to remove trailing zeroes. (2000 -> 2 Thousand) | Not Required, default is True
    """
    prettifiedNumber = prettify(number, roundOff, zeroes)
    if prettifiedNumber.endswith("K"):
        return prettifiedNumber[:-1] + " Thousand"
    elif prettifiedNumber.endswith("M"):
        return prettifiedNumber[:-1] + " Million"
    elif prettifiedNumber.endswith("B"):
        return prettifiedNumber[:-1] + " Billion"
    elif prettifiedNumber.endswith("T"):
        return prettifiedNumber[:-1] + " Trillion"
    else:
        return prettifiedNumber

def formatNumber(number):
    """ Formats a number by adding commas as place separators. """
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
            return ','.join(reversed(groups))

testCases = [100, 1000, 1500, 102300, 25570000, 199799, 353540000, 10004560000, 48955021670000]
for testCase in testCases:
    print(f"{testCase} -> {formatNumber(testCase)}")