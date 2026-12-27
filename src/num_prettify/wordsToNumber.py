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
        return words
    except Exception as e:
        if not isinstance(words, str):
            raise TypeError("Input must be a string.")
        else:
            raise ValueError(f"Error converting words to number: {e}")

    

def toNumbers(words):
    """ Converts a number in words to its numerical representation. Supports numbers up to duodecillion (10^36).
    Args:
        words (str): The number in words. (e.g., "one thousand two hundred thirty-four") | Required
    """

    words = toNumbersExternal(words)

    
    words = words.lower().split()
    total = 0
    current = 0

    isNegative = words[0] == "negative"
    if isNegative:
        words = words[1:]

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

    if isNegative:
        return -(total + current)
    else:
        return total + current