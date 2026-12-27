# num-prettify

A lightweight Python utility package for making numbers easier to read and convert.

`num-prettify` is created by **Hiruja Edurapola**. It provides short suffix notation, long-form suffixes, comma formatting, number-to-word conversion, and word-to-number conversion.

## Features

- Prettify numbers with `K`, `M`, `B`, and `T` suffixes
- Preserve extra digits or remove trailing zeroes
- Convert compact suffixes to words such as Thousand and Million
- Add comma separators to numbers
- Convert integers to English words through Decillion
- Convert English number words to integers through Duodecillion
- Supports Python 3.12 and newer

## Installation

```bash
pip install num-prettify
```

## Quick start

```python
import num_prettify as npf

npf.prettify(1345)
# '1.3K'

npf.prettifyWithWords(1500000)
# '1.5 Million'

npf.formatNumber(1234567)
# '1,234,567'

npf.toWords(123456)
# 'one hundred twenty three thousand four hundred fifty six'

npf.toNumbers("one hundred twenty-three thousand four hundred fifty-six")
# 123456
```

## Number prettification

### `prettify(number, roundOff=True, zeroes=True)`

Converts a number into a compact, human-readable string using `K` (thousand), `M` (million), `B` (billion), or `T` (trillion).

```python
from num_prettify import prettify

prettify(999)
# '999'

prettify(1345)
# '1.3K'

prettify(2000)
# '2.0K'

prettify(1234567)
# '1.2M'

prettify(987654321)
# '987.6M'
```

#### Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `number` | `int` or `float` | Required | Number to prettify. Integers are supported consistently; numbers larger than 999 trillion raise `ValueError`. |
| `roundOff` | `bool` | `True` | Controls whether one rounded decimal digit is shown. |
| `zeroes` | `bool` | `True` | Controls whether trailing decimal zeroes are retained. |

#### Keep the remaining digits

Use `noRoundingPrettify(number)` to avoid rounding the displayed decimal portion.

```python
from num_prettify import noRoundingPrettify

noRoundingPrettify(1345)
# '1.345K'

noRoundingPrettify(1234567)
# '1.234M'
```

#### Remove trailing zeroes

Use `noZeroesPrettify(number)` to omit a `.0` decimal suffix.

```python
from num_prettify import noZeroesPrettify

noZeroesPrettify(2000)
# '2K'

noZeroesPrettify(5000000)
# '5M'
```

You can also configure this behavior directly:

```python
prettify(2000, roundOff=True, zeroes=False)
# '2K'

prettify(1345, roundOff=False, zeroes=True)
# '1.345K'
```

### `prettifyWithWords(number, roundOff=True, zeroes=True)`

Returns the compact value with the suffix written as a word.

```python
from num_prettify import prettifyWithWords

prettifyWithWords(1345)
# '1.3 Thousand'

prettifyWithWords(1234567)
# '1.2 Million'

prettifyWithWords(2000000000)
# '2.0 Billion'

prettifyWithWords(5000000000000)
# '5.0 Trillion'
```

Supported word suffixes are:

- `K` → `Thousand`
- `M` → `Million`
- `B` → `Billion`
- `T` → `Trillion`

## Number formatting

### `formatNumber(number)`

Adds commas as thousands separators.

```python
from num_prettify import formatNumber

formatNumber(1000)
# '1,000'

formatNumber(1234567)
# '1,234,567'

formatNumber(9876543210)
# '9,876,543,210'
```

A value with three digits or fewer is returned unchanged. Passing a value that is not an `int` or `float` raises `TypeError`.

## Number words

### `toWords(number)`

Converts a number to lowercase English words. The implementation supports names from Thousand through Decillion.

```python
from num_prettify import toWords

toWords(0)
# 'zero'

toWords(23)
# 'twenty three'

toWords(123)
# 'one hundred twenty three'

toWords(123456)
# 'one hundred twenty three thousand four hundred fifty six'

toWords(123456789)
# 'one hundred twenty three million four hundred fifty six thousand seven hundred eighty nine'
```

Passing a value that is not an `int` or `float` raises `ValueError`. Values beyond Decillion raise `ValueError` with `Number is too large to convert to words.`

## Words to numbers

### `toNumbers(words)`

Converts a supported English number-word string into an integer.

```python
from num_prettify import toNumbers

toNumbers("twenty-three")
# 23

toNumbers("one hundred and twenty")
# 120

toNumbers("one thousand two hundred thirty-four")
# 1234

toNumbers("one million two hundred thousand")
# 1200000
```

The converter:

- Is case-insensitive
- Accepts hyphens
- Removes `and` and commas
- Supports scale words from Hundred through Duodecillion
- Raises `ValueError` for an unknown word
- Raises `ValueError` when the input cannot be converted

## Exceptions

| Situation | Exception |
| --- | --- |
| `prettify`, `formatNumber`, or `prettifyWithWords` receives a non-number | `TypeError` |
| `toWords` receives a non-number | `ValueError` |
| `toNumbers` receives an invalid word or value | `ValueError` |
| Number is beyond the supported prettify range | `ValueError` |
| Number is beyond Decillion in `toWords` | `ValueError` |

## License

MIT License. See [LICENSE](LICENSE).

## Author

Developed by [Hiruja Edurapola](https://hirujaedurapola.com).

- [Homepage](https://hirujaedurapola.com)
- [GitHub Repository](https://github.com/HirujaEdurapola/num-prettify)