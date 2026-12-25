from general import prettify

def prettifyWithWords(number, roundOff=True, zeroes=True):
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

testCases = [100, 1000, 1500, 102300, 25570000, 199799, 353540000, 10004560000, 48955021670000]
for testCase in testCases:
    print(f"{testCase} -> {prettifyWithWords(testCase)}")