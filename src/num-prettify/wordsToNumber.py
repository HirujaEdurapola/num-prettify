dictionary = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
    "thirteen": 13,
    "fourteen": 14,
    "fifteen": 15,
    "sixteen": 16,
    "seventeen": 17,
    "eighteen": 18,
    "nineteen": 19,
    "twenty": 20,
    "thirty": 30,
    "forty": 40,
    "fifty": 50,
    "sixty": 60,
    "seventy": 70,
    "eighty": 80,
    "ninety": 90,
    "hundred": 100,
    "thousand": 1000,
    "million": 1000000,
    "billion": 1000000000,
    "trillion": 1000000000000,
    "quadrillion": 1000000000000000,
    "quintillion": 1000000000000000000,
    "sextillion": 1000000000000000000000,
    "septillion": 1000000000000000000000000,
    "octillion": 1000000000000000000000000000,
    "nonillion": 1000000000000000000000000000000,
    "decillion": 1000000000000000000000000000000000,
    "undecillion": 1000000000000000000000000000000000000000,
    "duodecillion": 1000000000000000000000000000000000000000000000,
}

def toNumbersExternal(words):
    try:
        words = words.lower().replace("-", " ")
        words = words.replace(" and ", " ")
        words = words.replace(",", "")
        return toNumbers(words)
    except Exception as e:
        raise ValueError(f"Error converting words to number: {e}")

def toNumbers(words):
    """ Converts a number in words to its numerical representation.
    Args:
        words (str): The number in words. (e.g., "one thousand two hundred thirty-four") | Required
        WARNING: Only supports worded-numbers converted by num-prettify's `toWords` function. It may not work with other worded-numbers.
    """

    
    words = words.lower().split()
    total = 0
    current = 0

    for word in words:
        if word not in dictionary:
            raise ValueError(f"Invalid word: {word}")

        value = dictionary[word]

        if value == 100:
            current *= value
        elif value >= 1000:
            total += current * value
            current = 0
        else:
            current += value

    return total + current




from numberToWords import toWords
toWordsTestCases = [141, 1000, 1500, 102300, 25570000, 199799, 353540000, 10004560000, 48955021670000]
testCases = []

for testCase in toWordsTestCases:
    result = toWords(testCase)
    testCases.append(result)
    print(f"{testCase} -> {(result)}")

for testCase in testCases:
    result = toNumbers(testCase)
    print(f"{testCase} -> {result}")

newTestCases = ["one hundred forty-one", "one thousand", "one thousand five hundred", "one hundred two thousand three hundred", "twenty-five million five hundred seventy thousand", "one hundred ninety-nine thousand seven hundred ninety-nine", "three hundred fifty-three million five hundred forty thousand", "ten billion four hundred fifty-six thousand", "forty-eight trillion nine hundred fifty-five billion twenty-one million six hundred seventy thousand"]

for testCase in newTestCases:
    result = toNumbers(testCase)
    print(f"{testCase} -> {result}")